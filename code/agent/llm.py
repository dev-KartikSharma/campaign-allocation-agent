"""Provider-agnostic LLM & Vision client using httpx with usage tracking and retries."""

from __future__ import annotations

import base64
import json
import os
import random
import re
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import httpx

DEFAULT_MODELS: dict[str, str] = {
    "gemini": "gemini-3.5-flash-lite",
    "openai": "gpt-4o-mini",
    "anthropic": "claude-3-5-haiku-latest",
    "openrouter": "google/gemini-2.5-flash",
    "openai_compat": "gpt-4o-mini",
}

# Per-1M token pricing (input_usd, output_usd), aligned with code/evaluation/usage_report.py
PRICING_PER_1M: dict[str, tuple[float, float]] = {
    "gpt-4o": (2.50, 10.00),
    "gpt-4o-mini": (0.15, 0.60),
    "gpt-4.1": (2.00, 8.00),
    "gpt-4.1-mini": (0.40, 1.60),
    "gpt-4.1-nano": (0.10, 0.40),
    "o3-mini": (1.10, 4.40),
    "claude-3-5-sonnet": (3.00, 15.00),
    "claude-3-5-haiku": (0.80, 4.00),
    "claude-sonnet-4": (3.00, 15.00),
    "gemini-3.5-flash-lite": (0.10, 0.40),
    "gemini-3.5-flash": (0.15, 0.60),
    "gemini-3.1-flash-lite": (0.10, 0.40),
    "gemini-2.5-pro": (1.25, 10.00),
    "gemini-2.5-flash-lite": (0.10, 0.40),
    "gemini-2.5-flash": (0.15, 0.60),
    "gemini-2.0-flash": (0.10, 0.40),
    "deterministic-local": (0.0, 0.0),
    "none": (0.0, 0.0),
}


def load_dotenv(env_paths: list[Path] | None = None) -> None:
    """Load simple KEY=VALUE pairs from .env without overriding existing environment variables."""
    paths = env_paths or [Path(".env"), Path("code/.env")]
    for path in paths:
        if not path.is_file():
            continue
        for raw_line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, val = line.split("=", 1)
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = val


def estimate_cost_usd(model: str, input_tokens: int, output_tokens: int) -> float:
    m_low = (model or "").lower()
    for key, (in_rate, out_rate) in PRICING_PER_1M.items():
        if key in m_low:
            return round((input_tokens * in_rate + output_tokens * out_rate) / 1_000_000.0, 8)
    return 0.0


def auto_detect_provider(preferred: str = "auto") -> tuple[str, str, str | None]:
    """Resolve (provider, api_key, base_url) from environment variables.

    Raises RuntimeError with actionable setup guidance if no matching key is configured.
    """
    load_dotenv()
    pref = (preferred or "auto").strip().lower()

    if pref in ("auto", "gemini"):
        key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        if key:
            return ("gemini", key.strip(), None)
        if pref == "gemini":
            raise RuntimeError("GEMINI_API_KEY (or GOOGLE_API_KEY) is not set.")

    if pref in ("auto", "openai"):
        key = os.environ.get("OPENAI_API_KEY")
        base_url = os.environ.get("OPENAI_BASE_URL")
        if key and (pref == "openai" or not base_url):
            return ("openai", key.strip(), base_url.strip() if base_url else None)
        if pref == "openai":
            raise RuntimeError("OPENAI_API_KEY is not set.")

    if pref in ("auto", "anthropic"):
        key = os.environ.get("ANTHROPIC_API_KEY")
        if key:
            return ("anthropic", key.strip(), None)
        if pref == "anthropic":
            raise RuntimeError("ANTHROPIC_API_KEY is not set.")

    if pref in ("auto", "openrouter"):
        key = os.environ.get("OPENROUTER_API_KEY")
        if key:
            return ("openrouter", key.strip(), "https://openrouter.ai/api/v1")
        if pref == "openrouter":
            raise RuntimeError("OPENROUTER_API_KEY is not set.")

    if pref in ("auto", "openai_compat"):
        base_url = os.environ.get("OPENAI_BASE_URL")
        key = os.environ.get("OPENAI_API_KEY") or "local-key"
        if base_url:
            return ("openai_compat", key.strip(), base_url.strip())
        if pref == "openai_compat":
            raise RuntimeError("OPENAI_BASE_URL is not set for openai_compat provider.")

    raise RuntimeError(
        "No LLM API key detected. Set one of GEMINI_API_KEY, GOOGLE_API_KEY, OPENAI_API_KEY, "
        "ANTHROPIC_API_KEY, OPENROUTER_API_KEY, or OPENAI_BASE_URL (or run with --mode deterministic)."
    )


def extract_json_object(text: str) -> dict[str, Any]:
    """Parse a JSON object from raw model text, stripping markdown code fences if present."""
    cleaned = (text or "").strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r"\s*```$", "", cleaned)
    try:
        obj = json.loads(cleaned)
        if isinstance(obj, dict):
            return obj
    except json.JSONDecodeError:
        pass

    # Fallback: locate outermost {...}
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start != -1 and end != -1 and end > start:
        obj = json.loads(cleaned[start : end + 1])
        if isinstance(obj, dict):
            return obj
    raise ValueError(f"Model output did not contain a valid JSON object: {cleaned[:200]!r}")


@dataclass
class LLMCallResult:
    text: str
    provider: str
    model: str
    input_tokens: int
    output_tokens: int
    cost_usd: float
    latency_ms: int


class UsageTracker:
    """Thread-safe usage tracker compatible with code/evaluation/usage_report.py."""

    def __init__(self, run_id: str = "run") -> None:
        self.run_id = run_id
        self._lock = threading.Lock()
        self._calls: list[dict[str, Any]] = []
        self._notes: list[str] = []

    def record(
        self,
        provider: str,
        model: str,
        input_tokens: int,
        output_tokens: int,
        cost_usd: float | None = None,
        case_id: str | None = None,
        purpose: str = "plan",
        latency_ms: int = 0,
    ) -> dict[str, Any]:
        c_usd = (
            float(cost_usd)
            if cost_usd is not None
            else estimate_cost_usd(model, input_tokens, output_tokens)
        )
        entry: dict[str, Any] = {
            "provider": provider,
            "model": model,
            "input_tokens": int(input_tokens),
            "output_tokens": int(output_tokens),
            "cost_usd": round(c_usd, 8),
            "purpose": purpose,
            "latency_ms": int(latency_ms),
        }
        if case_id is not None:
            entry["case_id"] = case_id
        with self._lock:
            self._calls.append(entry)
        return entry

    def add_note(self, note: str) -> None:
        with self._lock:
            self._notes.append(note)

    def to_dict(self, num_requests: int) -> dict[str, Any]:
        with self._lock:
            calls_copy = list(self._calls)
            notes_copy = list(self._notes)
        return {
            "run_id": self.run_id,
            "num_requests": int(num_requests),
            "calls": calls_copy,
            "notes": notes_copy,
        }

    def save(self, path: str | Path, num_requests: int) -> Path:
        out = Path(path)
        out.parent.mkdir(parents=True, exist_ok=True)
        payload = self.to_dict(num_requests=num_requests)
        out.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        return out


@dataclass
class LLMClient:
    provider: str
    api_key: str
    model: str
    base_url: str | None = None
    timeout_s: float = 90.0
    max_retries: int = 5
    rpm_limit: float | None = None
    usage_tracker: UsageTracker | None = None
    _client: httpx.Client = field(init=False, repr=False)
    _rate_lock: threading.Lock = field(init=False, repr=False)
    _next_slot: float = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self._client = httpx.Client(timeout=self.timeout_s)
        self._rate_lock = threading.Lock()
        self._next_slot = 0.0

    def _wait_rate_slot(self) -> None:
        if not self.rpm_limit or self.rpm_limit <= 0:
            return
        min_interval = 60.0 / float(self.rpm_limit)
        with self._rate_lock:
            now = time.monotonic()
            if now < self._next_slot:
                sleep_for = self._next_slot - now
                self._next_slot += min_interval
            else:
                sleep_for = 0.0
                self._next_slot = now + min_interval
        if sleep_for > 0:
            time.sleep(sleep_for)

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> "LLMClient":
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.close()

    @classmethod
    def from_env(
        cls,
        provider: str = "auto",
        model: str | None = None,
        usage_tracker: UsageTracker | None = None,
        timeout_s: float = 90.0,
        rpm_limit: float | None = None,
    ) -> "LLMClient":
        prov, key, base_url = auto_detect_provider(provider)
        resolved_model = model or os.environ.get("LLM_MODEL") or DEFAULT_MODELS[prov]
        return cls(
            provider=prov,
            api_key=key,
            model=resolved_model,
            base_url=base_url,
            timeout_s=timeout_s,
            rpm_limit=rpm_limit,
            usage_tracker=usage_tracker,
        )

    def complete(
        self,
        system_prompt: str,
        user_prompt: str,
        images: list[tuple[str, bytes]] | None = None,
        temperature: float = 0.0,
        max_tokens: int = 4096,
        json_mode: bool = True,
        case_id: str | None = None,
        purpose: str = "plan",
    ) -> LLMCallResult:
        """Execute a completion call with retries and exponential backoff."""
        last_err: Exception | None = None
        for attempt in range(self.max_retries + 1):
            self._wait_rate_slot()
            t0 = time.perf_counter()
            try:
                if self.provider == "gemini":
                    res = self._call_gemini(
                        system_prompt, user_prompt, images, temperature, max_tokens, json_mode
                    )
                elif self.provider == "anthropic":
                    res = self._call_anthropic(
                        system_prompt, user_prompt, images, temperature, max_tokens
                    )
                elif self.provider in ("openai", "openrouter", "openai_compat"):
                    res = self._call_openai_compat(
                        system_prompt, user_prompt, images, temperature, max_tokens, json_mode
                    )
                else:
                    raise ValueError(f"Unsupported provider: {self.provider!r}")

                latency_ms = int((time.perf_counter() - t0) * 1000)
                res.latency_ms = latency_ms
                if self.usage_tracker is not None:
                    self.usage_tracker.record(
                        provider=res.provider,
                        model=res.model,
                        input_tokens=res.input_tokens,
                        output_tokens=res.output_tokens,
                        cost_usd=res.cost_usd,
                        case_id=case_id,
                        purpose=purpose,
                        latency_ms=latency_ms,
                    )
                return res
            except httpx.HTTPStatusError as exc:
                last_err = exc
                status = exc.response.status_code
                if status not in (408, 429, 500, 502, 503, 504) or attempt >= self.max_retries:
                    body = exc.response.text[:400]
                    raise RuntimeError(
                        f"{self.provider}/{self.model} HTTP {status}: {body}"
                    ) from exc
                if status == 429:
                    retry_after = exc.response.headers.get("retry-after")
                    if retry_after and retry_after.replace(".", "", 1).isdigit():
                        time.sleep(min(65.0, float(retry_after) + 0.5))
                        continue
                    time.sleep(min(65.0, 5.0 * (2.0**attempt) + random.uniform(0.5, 2.0)))
                    continue
            except (httpx.TimeoutException, httpx.TransportError) as exc:
                last_err = exc
                if attempt >= self.max_retries:
                    raise RuntimeError(f"{self.provider}/{self.model} network error: {exc}") from exc

            sleep_s = min(30.0, (2.0**attempt) + random.uniform(0.1, 0.8))
            time.sleep(sleep_s)

        raise RuntimeError(f"LLM call failed after retries: {last_err}")

    def complete_json(
        self,
        system_prompt: str,
        user_prompt: str,
        images: list[tuple[str, bytes]] | None = None,
        temperature: float = 0.0,
        max_tokens: int = 4096,
        case_id: str | None = None,
        purpose: str = "plan",
    ) -> tuple[dict[str, Any], LLMCallResult]:
        res = self.complete(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            images=images,
            temperature=temperature,
            max_tokens=max_tokens,
            json_mode=True,
            case_id=case_id,
            purpose=purpose,
        )
        return extract_json_object(res.text), res

    def _call_gemini(
        self,
        system_prompt: str,
        user_prompt: str,
        images: list[tuple[str, bytes]] | None,
        temperature: float,
        max_tokens: int,
        json_mode: bool,
    ) -> LLMCallResult:
        base = (
            self.base_url
            or os.environ.get("GEMINI_BASE_URL")
            or "https://generativelanguage.googleapis.com/v1beta/models"
        ).rstrip("/")
        url = f"{base}/{self.model}:generateContent"
        parts: list[dict[str, Any]] = [{"text": user_prompt}]
        for mime_type, raw_bytes in images or []:
            parts.append(
                {
                    "inline_data": {
                        "mime_type": mime_type,
                        "data": base64.b64encode(raw_bytes).decode("ascii"),
                    }
                }
            )
        gen_cfg: dict[str, Any] = {
            "temperature": temperature,
            "maxOutputTokens": max_tokens,
        }
        if json_mode:
            gen_cfg["responseMimeType"] = "application/json"

        payload: dict[str, Any] = {
            "system_instruction": {"parts": [{"text": system_prompt}]},
            "contents": [{"role": "user", "parts": parts}],
            "generationConfig": gen_cfg,
        }
        resp = self._client.post(url, params={"key": self.api_key}, json=payload)
        resp.raise_for_status()
        data = resp.json()

        candidates = data.get("candidates") or []
        text = ""
        if candidates:
            c_parts = candidates[0].get("content", {}).get("parts") or []
            text = "".join(p.get("text", "") for p in c_parts if isinstance(p, dict))

        usage = data.get("usageMetadata") or {}
        in_tok = int(usage.get("promptTokenCount") or 0)
        out_tok = int(usage.get("candidatesTokenCount") or 0)
        return LLMCallResult(
            text=text,
            provider=self.provider,
            model=self.model,
            input_tokens=in_tok,
            output_tokens=out_tok,
            cost_usd=estimate_cost_usd(self.model, in_tok, out_tok),
            latency_ms=0,
        )

    def _call_openai_compat(
        self,
        system_prompt: str,
        user_prompt: str,
        images: list[tuple[str, bytes]] | None,
        temperature: float,
        max_tokens: int,
        json_mode: bool,
    ) -> LLMCallResult:
        base = (self.base_url or "https://api.openai.com/v1").rstrip("/")
        url = f"{base}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        if images:
            user_content: Any = [{"type": "text", "text": user_prompt}]
            for mime_type, raw_bytes in images:
                b64 = base64.b64encode(raw_bytes).decode("ascii")
                user_content.append(
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:{mime_type};base64,{b64}"},
                    }
                )
        else:
            user_content = user_prompt

        payload: dict[str, Any] = {
            "model": self.model,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content},
            ],
        }
        if json_mode:
            payload["response_format"] = {"type": "json_object"}

        resp = self._client.post(url, headers=headers, json=payload)
        resp.raise_for_status()
        data = resp.json()
        text = data["choices"][0]["message"]["content"] or ""
        usage = data.get("usage") or {}
        in_tok = int(usage.get("prompt_tokens") or 0)
        out_tok = int(usage.get("completion_tokens") or 0)
        return LLMCallResult(
            text=text,
            provider=self.provider,
            model=self.model,
            input_tokens=in_tok,
            output_tokens=out_tok,
            cost_usd=estimate_cost_usd(self.model, in_tok, out_tok),
            latency_ms=0,
        )

    def _call_anthropic(
        self,
        system_prompt: str,
        user_prompt: str,
        images: list[tuple[str, bytes]] | None,
        temperature: float,
        max_tokens: int,
    ) -> LLMCallResult:
        url = "https://api.anthropic.com/v1/messages"
        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        }
        content: list[dict[str, Any]] = []
        for mime_type, raw_bytes in images or []:
            content.append(
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": mime_type,
                        "data": base64.b64encode(raw_bytes).decode("ascii"),
                    },
                }
            )
        content.append({"type": "text", "text": user_prompt})
        payload: dict[str, Any] = {
            "model": self.model,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "system": system_prompt,
            "messages": [{"role": "user", "content": content}],
        }
        resp = self._client.post(url, headers=headers, json=payload)
        resp.raise_for_status()
        data = resp.json()
        blocks = data.get("content") or []
        text = "".join(b.get("text", "") for b in blocks if isinstance(b, dict) and b.get("type") == "text")
        usage = data.get("usage") or {}
        in_tok = int(usage.get("input_tokens") or 0)
        out_tok = int(usage.get("output_tokens") or 0)
        return LLMCallResult(
            text=text,
            provider=self.provider,
            model=self.model,
            input_tokens=in_tok,
            output_tokens=out_tok,
            cost_usd=estimate_cost_usd(self.model, in_tok, out_tok),
            latency_ms=0,
        )
