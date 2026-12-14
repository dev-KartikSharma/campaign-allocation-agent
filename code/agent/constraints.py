"""Structured question-constraint & feasibility parser for marketing requests."""

from __future__ import annotations

import datetime as dt
import math
import re
from typing import Any

_MIN_OUTCOMES_RE = re.compile(
    r"at least\s+(\d+)\s+confirmed\s+outcomes?",
    re.IGNORECASE,
)

_FULL_BLOCK_RE = re.compile(
    r"(no partial blocks|full-budget alternatives|at most one complete block|book at most one|use at most one.*reservation)",
    re.IGNORECASE,
)

_SHARED_CAP_COVERS_RE = re.compile(
    r"shared cap covers\s+([^\.]+?)(?:\s+together)?\.",
    re.IGNORECASE,
)

_SHARED_CAP_ENTRY_RE = re.compile(
    r"shared cap published and effective on\s+(\d{4}-\d{2}-\d{2})\s+(?:was|is)\s+\$(\d+(?:\.\d+)?)",
    re.IGNORECASE,
)

_SIGNED_CONTRIB_SENTENCE_RE = re.compile(
    r"signed contribution terms published and effective on\s+(\d{4}-\d{2}-\d{2})\s+(?:were|are)\s+([^\.]+)\.",
    re.IGNORECASE,
)

_AD_DOLLAR_PAIR_RE = re.compile(
    r"\$(\d+(?:\.\d+)?)\s+(?:per\s+qualifying\s+\w+\s+)?for\s+(ad_\d+)",
    re.IGNORECASE,
)

_AD_ID_RE = re.compile(r"\bad_\d+\b")

_PER_ARM_RE = re.compile(
    r"\$(\d+(?:\.\d+)?)\s+(?:of\s+media\s+)?(?:for\s+each|per)\s+arm",
    re.IGNORECASE,
)

_ONE_TIME_FEE_RE = re.compile(
    r"(?:one-time|flat|setup|production|creative|editing)\s+(?:fee|cost)(?:\s+of)?\s+\$(\d+(?:\.\d+)?)"
    r"|\$(\d+(?:\.\d+)?)\s+(?:one-time|flat|setup|production)\s+(?:fee|cost)"
    r"|\$(\d+(?:\.\d+)?)\s+once\b",
    re.IGNORECASE,
)

_PROPOSE_TEST_RE = re.compile(
    r"(recommend\s+(?:a|an|one)\s+(?:single\s+)?(?:[\w-]+\s+){0,3}(?:test|comparison|experiment|edit\s+for\s+a\s+future\s+test)"
    r"|propose\s+(?:a|an|one)\s+(?:single\s+)?(?:[\w-]+\s+){0,3}(?:test|comparison|experiment)"
    r"|draft\s+(?:a|an|one)\s+(?:[\w-]+\s+){0,2}(?:test|comparison|experiment)"
    r"|specify\s+(?:a|an|one)\s+follow-up"
    r"|how\s+would\s+you\s+test|what\s+to\s+test\s+next|assess\s+a\s+separate\s+test"
    r"|price\s+the\s+[\w\s]+?(?:test|experiment)|a/b\s+design|opening-copy\s+test|opening\s+test"
    r"|testable\s+sentence|sketch\s+the\s+two-arm|two-arm\s+\w+\s+(?:test|experiment|comparison)"
    r"|copy\s+experiment|future\s+test|follow-up\s+test|split\s+test|borrow\s+that\s+angle"
    r"|try\s+an\s+earlier|test\s+slot|next\s+test|draft\s+creative\s+question|what\s+would\s+justify\s+switching)",
    re.IGNORECASE,
)

_CREATIVE_REC_RE = re.compile(
    r"(creative\s+edit|creative\s+brief|new\s+creative|video\s+opening|opening\s+scene|opening\s+edit"
    r"|cut\s+that\s+opens|headline|copy|carousel|image|what\s+to\s+test\s+next|draft\s+creative\s+question"
    r"|prompt|testable\s+sentence|peer\s+creative|borrow\s+that\s+angle|cta\b|hook|caption|overlay|poster|wording|opening-copy)",
    re.IGNORECASE,
)

_PEER_IDEA_RE = re.compile(
    r"(peer\s+(?:creative|ad|benchmark|performance|comparison)|competitor|similar\s+compan|borrow\s+that\s+angle|rival|benchmark)",
    re.IGNORECASE,
)

_MONTHS = {
    "january": 1, "jan": 1,
    "february": 2, "feb": 2,
    "march": 3, "mar": 3,
    "april": 4, "apr": 4,
    "may": 5,
    "june": 6, "jun": 6,
    "july": 7, "jul": 7,
    "august": 8, "aug": 8,
    "september": 9, "sep": 9, "sept": 9,
    "october": 10, "oct": 10,
    "november": 11, "nov": 11,
    "december": 12, "dec": 12,
}

_MONTH_PAT = (
    r"(?:January|February|March|April|May|June|July|August|September|October|November|December"
    r"|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)"
)
_DATE_PAT = rf"(?:\d{{4}}-\d{{2}}-\d{{2}}|{_MONTH_PAT}\s+\d{{1,2}})"

_DEADLINE_DATE_RE = re.compile(
    rf"(?:(?:report|settle|result|readout|needed)\s+by|review\s+(?:date\s+)?is\s+on|by\s+the)\s+({_DATE_PAT})"
    rf"|({_DATE_PAT})\s+(?:result\s+deadline|readout|review)",
    re.IGNORECASE,
)

_START_DATE_RE = re.compile(
    rf"(?:test\s+slot\s+is|begins|start)\s+({_DATE_PAT})",
    re.IGNORECASE,
)

_REVIEW_DAYS_RE = re.compile(
    r"allow\s+(\w+)\s+(?:more\s+)?days?\s+after\s+delivery"
    r"|(\w+)\s+days?\s+(?:to\s+settle|for\s+reporting|reporting\s+window|review\s+window|return\s+window)",
    re.IGNORECASE,
)

_DELIVERY_DAYS_RE = re.compile(
    r"(\w+)\s+days?\s+(?:to\s+run|of\s+delivery|for\s+delivery|delivery\s+window)",
    re.IGNORECASE,
)

_SINGLE_SLOT_INV_RE = re.compile(
    r"(?:book|takes|needs)\s+(\d+)\s+(?:distinct\s+|unique\s+)?eligible\s+\w+\s*(?:per\s+arm)?.*?"
    r"(\d+)\s+available\s+per\s+arm.*?"
    r"(\d+)\s+(?:assigned\s+)?per\s+arm\s+(?:per|each)\s+day",
    re.IGNORECASE | re.DOTALL,
)

_NAMED_SLOT_RE = re.compile(
    r"(Standard|Accelerated)\s+costs\s+\$(\d+(?:\.\d+)?)\s+total,\s+needs\s+(\d+)[^\.]+?"
    r"(?:(?:has\s+(\d+)\s+(?:approved\s+unique\s+|available\s+)?(?:users\s+)?per\s+arm.*?delivers?\s+(\d+)\s+per\s+arm\s+per\s+day)"
    r"|(?:can\s+deliver\s+(\d+)\s+per\s+arm\s+per\s+day.*?has\s+(\d+)\s+(?:approved\s+unique\s+|available\s+)?(?:users\s+)?per\s+arm))",
    re.IGNORECASE,
)

_WORST_CASE_COHORT_RE = re.compile(
    r"fixed\s+(\d+)-[\w\s]+cohort.*?(\d+)\s+(?:have\s+been\s+)?adjudicated\s+and\s+(\w+)\s+(?:are|is)\s+unresolved",
    re.IGNORECASE | re.DOTALL,
)

_WORD_TO_INT = {
    "zero": 0,
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
}


def _to_int(token: str | None) -> int | None:
    if not token:
        return None
    t = token.strip().lower()
    if t.isdigit():
        return int(t)
    return _WORD_TO_INT.get(t)


def _parse_date_token(token: str, as_of: str) -> dt.date | None:
    s = token.strip()
    if re.match(r"^\d{4}-\d{2}-\d{2}$", s):
        try:
            return dt.date.fromisoformat(s)
        except ValueError:
            return None
    parts = s.split()
    if len(parts) == 2 and parts[0].lower() in _MONTHS and parts[1].isdigit():
        month = _MONTHS[parts[0].lower()]
        day = int(parts[1])
        ref_year = int(as_of[:4]) if as_of and len(as_of) >= 4 and as_of[:4].isdigit() else 2026
        try:
            cand = dt.date(ref_year, month, day)
        except ValueError:
            return None
        if as_of and len(as_of) >= 10:
            try:
                d_as_of = dt.date.fromisoformat(as_of[:10])
                # Handle Dec -> Jan rollover if needed
                if (d_as_of - cand).days > 180:
                    cand = dt.date(ref_year + 1, month, day)
            except ValueError:
                pass
        return cand
    return None


def parse_question_constraints(
    request: dict[str, Any],
    evidence: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Extract structured constraints, test pricing/timing, and flags from question + active ad_limits."""
    question = request.get("question") or ""
    as_of = request.get("as_of") or ""

    active_limit_reasons: list[str] = []
    if evidence:
        for lim in (evidence.get("active_ad_limits") or {}).values():
            reason = lim.get("reason")
            if reason:
                active_limit_reasons.append(str(reason))
    combined_text = question + ("\n" + "\n".join(active_limit_reasons) if active_limit_reasons else "")

    # 1. Minimum confirmed outcomes
    min_confirmed_outcomes = 0
    m_min = _MIN_OUTCOMES_RE.search(question)
    if m_min:
        min_confirmed_outcomes = int(m_min.group(1))

    # 2. Single full-block / mutually exclusive reservation mode
    single_full_block = bool(_FULL_BLOCK_RE.search(question))

    # 3. Shared caps across multiple ads (strictly effective <= as_of)
    shared_caps: list[dict[str, Any]] = []
    m_cov = _SHARED_CAP_COVERS_RE.search(question)
    if m_cov:
        ad_ids = sorted(set(_AD_ID_RE.findall(m_cov.group(1))))
        entries = _SHARED_CAP_ENTRY_RE.findall(question)
        applicable = [
            (eff_date, float(amount))
            for eff_date, amount in entries
            if not as_of or eff_date <= as_of
        ]
        if ad_ids and applicable:
            applicable.sort(key=lambda x: x[0])
            latest_date, latest_amount = applicable[-1]
            shared_caps.append(
                {
                    "ad_ids": ad_ids,
                    "effective_on": latest_date,
                    "max_spend_usd": latest_amount,
                }
            )

    # 3b. Per-ad signed contribution terms stated directly in question (strictly effective <= as_of)
    ad_contributions: dict[str, float] = {}
    contrib_entries = _SIGNED_CONTRIB_SENTENCE_RE.findall(question)
    applicable_contribs = [
        (eff_date, body)
        for eff_date, body in contrib_entries
        if not as_of or eff_date <= as_of
    ]
    applicable_contribs.sort(key=lambda x: x[0])
    for _, body in applicable_contribs:
        for amt_s, ad_id in _AD_DOLLAR_PAIR_RE.findall(body):
            ad_contributions[ad_id] = float(amt_s)

    # 4. Test deadline & start date parsing (supports YYYY-MM-DD and "Month Day")
    deadline_date_obj: dt.date | None = None
    m_dl = _DEADLINE_DATE_RE.search(question) or _DEADLINE_DATE_RE.search(combined_text)
    if m_dl:
        dl_tok = m_dl.group(1) or m_dl.group(2)
        if dl_tok:
            deadline_date_obj = _parse_date_token(dl_tok, as_of)

    start_date_obj: dt.date | None = None
    m_st = _START_DATE_RE.search(combined_text)
    if m_st:
        start_date_obj = _parse_date_token(m_st.group(1), as_of)
    elif as_of:
        start_date_obj = _parse_date_token(as_of[:10], as_of)

    review_days = 0
    m_rev = _REVIEW_DAYS_RE.search(combined_text)
    if m_rev:
        rv = _to_int(m_rev.group(1) or m_rev.group(2))
        if rv is not None:
            review_days = rv

    # 5. Proposed test pricing & slot/deadline feasibility (question + active ad_limits.reason)
    per_arm_usd: float | None = None
    one_time_fee_usd = 0.0
    estimated_test_cost_usd: float | None = None
    fits_deadline: bool | None = None
    test_slots: list[dict[str, Any]] = []

    named_matches = list(_NAMED_SLOT_RE.finditer(combined_text))
    if named_matches:
        for m in named_matches:
            slot_name = m.group(1)
            total_cost = float(m.group(2))
            needed = int(m.group(3))
            if m.group(4) and m.group(5):
                available = int(m.group(4))
                daily = int(m.group(5))
            else:
                daily = int(m.group(6))
                available = int(m.group(7))
            delivery_days = math.ceil(needed / daily) if daily > 0 else 0
            inv_ok = available >= needed
            result_date_obj = (
                start_date_obj + dt.timedelta(days=delivery_days + review_days)
                if start_date_obj
                else None
            )
            dl_ok = (
                result_date_obj <= deadline_date_obj
                if (result_date_obj and deadline_date_obj)
                else None
            )
            test_slots.append(
                {
                    "name": slot_name,
                    "estimated_cost_usd": total_cost,
                    "needed_per_arm": needed,
                    "available_per_arm": available,
                    "daily_per_arm": daily,
                    "delivery_days": delivery_days,
                    "review_days": review_days,
                    "result_date": result_date_obj.isoformat() if result_date_obj else None,
                    "inventory_feasible": inv_ok,
                    "fits_deadline": bool(inv_ok and dl_ok) if dl_ok is not None else inv_ok,
                }
            )
        feasible_slots = [s for s in test_slots if s["inventory_feasible"] and s["fits_deadline"]]
        if feasible_slots:
            chosen = max(feasible_slots, key=lambda s: (s["needed_per_arm"], s["estimated_cost_usd"]))
            estimated_test_cost_usd = chosen["estimated_cost_usd"]
            fits_deadline = True
        else:
            # Pick the cheaper / closest slot for reporting infeasibility
            chosen = min(test_slots, key=lambda s: s["estimated_cost_usd"])
            estimated_test_cost_usd = chosen["estimated_cost_usd"]
            fits_deadline = False
    else:
        m_arm = _PER_ARM_RE.search(combined_text)
        if m_arm:
            per_arm_usd = float(m_arm.group(1))

        seen_fee_spans: set[tuple[int, int]] = set()
        for m_fee in _ONE_TIME_FEE_RE.finditer(combined_text):
            if m_fee.span() in seen_fee_spans:
                continue
            seen_fee_spans.add(m_fee.span())
            fee_str = m_fee.group(1) or m_fee.group(2) or m_fee.group(3)
            if fee_str:
                one_time_fee_usd += float(fee_str)

        if per_arm_usd is not None:
            estimated_test_cost_usd = round(2.0 * per_arm_usd + one_time_fee_usd, 2)
        elif one_time_fee_usd > 0:
            estimated_test_cost_usd = round(one_time_fee_usd, 2)

        delivery_days = 0
        inv_ok = True
        m_inv = _SINGLE_SLOT_INV_RE.search(combined_text)
        if m_inv:
            needed = int(m_inv.group(1))
            available = int(m_inv.group(2))
            daily = int(m_inv.group(3))
            inv_ok = available >= needed
            delivery_days = math.ceil(needed / daily) if daily > 0 else 0
        else:
            m_run = _DELIVERY_DAYS_RE.search(combined_text)
            if m_run:
                dd = _to_int(m_run.group(1))
                if dd is not None:
                    delivery_days = dd

        if deadline_date_obj and start_date_obj and (delivery_days > 0 or review_days > 0):
            result_date_obj = start_date_obj + dt.timedelta(days=delivery_days + review_days)
            fits_deadline = bool(inv_ok and (result_date_obj <= deadline_date_obj))

    # 6. Adjudicated / worst-case secondary cohort bound (e.g. case_642)
    worst_case_bound: dict[str, Any] | None = None
    m_wc = _WORST_CASE_COHORT_RE.search(question)
    if m_wc:
        cohort = _to_int(m_wc.group(1))
        adjudicated = _to_int(m_wc.group(2))
        unresolved = _to_int(m_wc.group(3))
        m_obs = re.search(r"records?\s+(\d+)\s+\w+\s+among\s+the\s+\d+\s+adjudicated", question, re.I)
        observed_bad = int(m_obs.group(1)) if m_obs else 0
        if cohort and cohort > 0 and unresolved is not None:
            best_pct = round(100.0 * observed_bad / cohort, 2)
            worst_pct = round(100.0 * (observed_bad + unresolved) / cohort, 2)
            sec_limit = float(request.get("secondary_limit_pct") or 0.0)
            max_tolerable_total = int(cohort * sec_limit / 100.0 + 1e-9)
            max_additional = max(0, max_tolerable_total - observed_bad)
            worst_case_bound = {
                "cohort_size": cohort,
                "adjudicated": adjudicated,
                "unresolved": unresolved,
                "observed_bad": observed_bad,
                "best_case_pct": best_pct,
                "worst_case_pct": worst_pct,
                "max_additional_tolerable": max_additional,
                "passes_worst_case_limit": worst_pct <= sec_limit + 1e-9,
            }

    asks_for_proposed_test = bool(_PROPOSE_TEST_RE.search(question)) or (
        estimated_test_cost_usd is not None
    )
    asks_for_creative_rec = bool(_CREATIVE_REC_RE.search(question)) or asks_for_proposed_test
    asks_for_peer_idea = bool(_PEER_IDEA_RE.search(question)) or bool(
        evidence and evidence.get("peer_ads") and re.search(r"\bpeer\b|\bborrow\b|\bcompetitor\b|\bbenchmark\b", question, re.I)
    )

    return {
        "min_confirmed_outcomes": min_confirmed_outcomes,
        "single_full_block": single_full_block,
        "shared_caps": shared_caps,
        "ad_contributions": ad_contributions,
        "per_arm_usd": per_arm_usd,
        "one_time_fee_usd": one_time_fee_usd,
        "estimated_test_cost_usd": estimated_test_cost_usd,
        "start_date": start_date_obj.isoformat() if start_date_obj else None,
        "deadline_date": deadline_date_obj.isoformat() if deadline_date_obj else None,
        "fits_deadline": fits_deadline,
        "test_slots": test_slots,
        "worst_case_bound": worst_case_bound,
        "asks_for_proposed_test": asks_for_proposed_test,
        "asks_for_creative_rec": asks_for_creative_rec,
        "asks_for_peer_idea": asks_for_peer_idea,
    }
