"""Multimodal creative catalog and persistent per-media-path cache."""

from __future__ import annotations

import io
import json
import threading
from pathlib import Path
from typing import Any

from PIL import Image

from .llm import LLMClient

_IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp"}
_VIDEO_EXTS = {".mp4", ".mov", ".webm"}

_VISION_SYSTEM_PROMPT = (
    "You are a marketing creative analyst. Inspect the provided ad image and metadata. "
    "Return a compact JSON object with keys: "
    '"summary" (1-2 sentences), '
    '"visual_elements" (list of 2-5 concise strings), '
    '"on_screen_text" (list of exact visible text snippets), '
    '"cta_visual" (short string or null).'
)


def _encode_image_jpeg(image_path: Path, max_dim: int = 768) -> tuple[bytes, int, int]:
    """Open an image with PIL, resize if larger than max_dim, and return (jpeg_bytes, w, h)."""
    with Image.open(image_path) as img:
        orig_w, orig_h = img.size
        rgb = img.convert("RGB")
        if max(rgb.size) > max_dim:
            rgb.thumbnail((max_dim, max_dim))
        buf = io.BytesIO()
        rgb.save(buf, format="JPEG", quality=82)
        return buf.getvalue(), orig_w, orig_h


class CreativeCatalog:
    """Thread-safe persistent cache of visual/copy descriptions keyed by media_path."""

    def __init__(
        self,
        dataset_dir: str | Path = "dataset",
        cache_path: str | Path = "code/cache/creative_catalog.json",
    ) -> None:
        self.dataset_dir = Path(dataset_dir).resolve()
        self.cache_path = Path(cache_path)
        self._lock = threading.Lock()
        self._path_locks: dict[str, threading.Lock] = {}
        self._cache: dict[str, dict[str, Any]] = {}
        self._load()

    def _load(self) -> None:
        if self.cache_path.is_file():
            try:
                data = json.loads(self.cache_path.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    self._cache = data
            except Exception:
                self._cache = {}

    def save(self) -> None:
        with self._lock:
            self.cache_path.parent.mkdir(parents=True, exist_ok=True)
            self.cache_path.write_text(
                json.dumps(self._cache, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )

    def _resolve_media_file(self, rel_path: str) -> Path:
        p = Path(rel_path)
        if p.is_absolute():
            return p
        cand = self.dataset_dir / rel_path
        if cand.exists():
            return cand
        cand2 = self.dataset_dir / "media" / p.name
        return cand2

    def describe_media_path(
        self,
        rel_path: str,
        ad: dict[str, Any],
        llm_client: LLMClient | None = None,
        use_vision: bool = False,
        case_id: str | None = None,
    ) -> dict[str, Any]:
        """Return cached or freshly inspected description for one media_path."""
        with self._lock:
            cached = self._cache.get(rel_path)
            if cached is not None and (not use_vision or cached.get("vision_analyzed")):
                return dict(cached)
            path_lock = self._path_locks.setdefault(rel_path, threading.Lock())

        with path_lock:
            with self._lock:
                cached = self._cache.get(rel_path)
                if cached is not None and (not use_vision or cached.get("vision_analyzed")):
                    return dict(cached)
            return self._compute_and_cache_media(rel_path, ad, llm_client, use_vision, case_id)

    def _compute_and_cache_media(
        self,
        rel_path: str,
        ad: dict[str, Any],
        llm_client: LLMClient | None = None,
        use_vision: bool = False,
        case_id: str | None = None,
    ) -> dict[str, Any]:

        file_path = self._resolve_media_file(rel_path)
        ext = file_path.suffix.lower()
        exists = file_path.is_file()
        size_bytes = file_path.stat().st_size if exists else 0

        entry: dict[str, Any] = {
            "media_path": rel_path,
            "media_type": "video" if ext in _VIDEO_EXTS else ("image" if ext in _IMAGE_EXTS else "other"),
            "exists": exists,
            "size_bytes": size_bytes,
            "vision_analyzed": False,
        }

        if exists and ext in _IMAGE_EXTS:
            try:
                jpeg_bytes, orig_w, orig_h = _encode_image_jpeg(file_path)
                entry["dimensions"] = f"{orig_w}x{orig_h}"
                if use_vision and llm_client is not None:
                    user_prompt = (
                        f"Ad ID: {ad.get('ad_id')} ({ad.get('ad_source')})\n"
                        f"Format: {ad.get('format')} | Language: {ad.get('language')}\n"
                        f"Headline: {ad.get('headline')}\n"
                        f"Body copy: {ad.get('body_copy')}\n"
                        f"CTA: {ad.get('cta')}\n"
                        f"File: {rel_path}\n"
                        "Describe the exact visual details relevant to marketing performance."
                    )
                    try:
                        parsed, _ = llm_client.complete_json(
                            system_prompt=_VISION_SYSTEM_PROMPT,
                            user_prompt=user_prompt,
                            images=[("image/jpeg", jpeg_bytes)],
                            temperature=0.0,
                            max_tokens=512,
                            case_id=case_id,
                            purpose="vision_catalog",
                        )
                        entry.update(
                            {
                                "summary": parsed.get("summary") or "",
                                "visual_elements": parsed.get("visual_elements") or [],
                                "on_screen_text": parsed.get("on_screen_text") or [],
                                "cta_visual": parsed.get("cta_visual"),
                                "vision_analyzed": True,
                            }
                        )
                    except Exception as exc:
                        entry["vision_error"] = str(exc)[:180]
            except Exception as exc:
                entry["image_error"] = str(exc)[:180]
        elif exists and ext in _VIDEO_EXTS:
            entry["summary"] = (
                f"Video asset ({file_path.name}, {round(size_bytes / 1024.0, 1)} KB). "
                "Use video_segment_metrics timestamps and ad copy for segment-level analysis."
            )
            # Optional native Gemini video inspection for small clips (< 4 MB)
            if (
                use_vision
                and llm_client is not None
                and llm_client.provider == "gemini"
                and 0 < size_bytes <= 4 * 1024 * 1024
            ):
                try:
                    raw_video = file_path.read_bytes()
                    user_prompt = (
                        f"Ad ID: {ad.get('ad_id')} ({ad.get('ad_source')})\n"
                        f"Headline: {ad.get('headline')} | Copy: {ad.get('body_copy')} | CTA: {ad.get('cta')}\n"
                        "Summarize the opening scene, key product demo timestamps (MM:SS), and on-screen text."
                    )
                    parsed, _ = llm_client.complete_json(
                        system_prompt=_VISION_SYSTEM_PROMPT,
                        user_prompt=user_prompt,
                        images=[("video/mp4", raw_video)],
                        temperature=0.0,
                        max_tokens=512,
                        case_id=case_id,
                        purpose="vision_video_catalog",
                    )
                    entry.update(
                        {
                            "summary": parsed.get("summary") or entry["summary"],
                            "visual_elements": parsed.get("visual_elements") or [],
                            "on_screen_text": parsed.get("on_screen_text") or [],
                            "cta_visual": parsed.get("cta_visual"),
                            "vision_analyzed": True,
                        }
                    )
                except Exception as exc:
                    entry["vision_error"] = str(exc)[:180]

        if not entry.get("summary"):
            entry["summary"] = (
                f"{ad.get('format') or 'Ad'} creative ({ad.get('language') or 'n/a'}): "
                f"headline={ad.get('headline')!r}, cta={ad.get('cta')!r}."
            )

        with self._lock:
            self._cache[rel_path] = entry
        return dict(entry)

    def summarize_case_creatives(
        self,
        evidence: dict[str, Any],
        llm_client: LLMClient | None = None,
        use_vision: bool = False,
        max_carousel_images: int = 2,
    ) -> dict[str, dict[str, Any]]:
        """Build compact creative metadata + visual descriptions for all ads in a case."""
        case_id = evidence.get("case_id")
        all_ads: dict[str, dict[str, Any]] = {}
        for ad in evidence.get("campaign_ads", []) + evidence.get("peer_ads", []):
            all_ads[ad["ad_id"]] = ad
        for d in evidence.get("deliveries", []) + evidence.get("peer_deliveries", []):
            if d.get("ad"):
                all_ads[d["ad_id"]] = d["ad"]

        # Map video segments by ad_id
        segs_by_ad: dict[str, list[dict[str, Any]]] = {}
        for d in evidence.get("deliveries", []) + evidence.get("peer_deliveries", []):
            if d.get("video_segments"):
                segs_by_ad.setdefault(d["ad_id"], []).extend(d["video_segments"])

        summaries: dict[str, dict[str, Any]] = {}
        for ad_id, ad in sorted(all_ads.items()):
            media_paths: list[str] = ad.get("media_paths") or []
            media_desc: list[dict[str, Any]] = []
            # For multi-image carousels, inspect first max_carousel_images with vision to stay token-efficient
            for idx, mp in enumerate(media_paths):
                allow_v = use_vision and (idx < max_carousel_images)
                media_desc.append(
                    self.describe_media_path(
                        rel_path=mp,
                        ad=ad,
                        llm_client=llm_client,
                        use_vision=allow_v,
                        case_id=case_id,
                    )
                )
            summaries[ad_id] = {
                "ad_id": ad_id,
                "ad_source": ad.get("ad_source"),
                "format": ad.get("format"),
                "language": ad.get("language"),
                "headline": ad.get("headline"),
                "body_copy": ad.get("body_copy"),
                "cta": ad.get("cta"),
                "media_paths": media_paths,
                "media_descriptions": media_desc,
                "video_segments": [
                    {
                        "segment_report_id": s["segment_report_id"],
                        "timestamp_range": (
                            f"{int(s['segment_start_ms'] // 60000):02d}:"
                            f"{(int(s['segment_start_ms']) % 60000) / 1000.0:04.1f}–"
                            f"{int(s['segment_end_ms'] // 60000):02d}:"
                            f"{(int(s['segment_end_ms']) % 60000) / 1000.0:04.1f}"
                            if (int(s["segment_start_ms"]) % 1000 != 0 or int(s["segment_end_ms"]) % 1000 != 0)
                            else s["timestamp_range"]
                        ),
                        "playbacks_at_start": s.get("playbacks_at_start"),
                        "playbacks_at_end": s.get("playbacks_at_end"),
                        "retention_pct": s.get("retention_pct"),
                        "notes": s.get("notes") or s.get("segment_label"),
                    }
                    for s in segs_by_ad.get(ad_id, [])
                ],
            }
        return summaries
