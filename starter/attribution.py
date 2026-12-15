"""CP3 · Quy lỗi: gắn nhãn mỗi lượt trượt cho phần hỏng ĐẦU TIÊN (Video L3).

Bộ nhãn và thứ tự xét: docs/FAILURE_TAXONOMY.md.
"""
from __future__ import annotations

import re
from collections import Counter
from datetime import datetime

from logix.world import DATE_PATTERN

LABELS = ("CHECKER", "SENSE", "CONTRACT", "KNOW", "DECIDE", "ACT")


def normalize_date(value) -> str | None:
    """Đưa ngày về ISO nếu đọc được ở một trong các dạng yyyy-mm-dd, dd/mm/yyyy, dd-mm-yyyy."""
    if not isinstance(value, str):
        return None
    v = value.strip()
    for fmt, pat in (("%Y-%m-%d", DATE_PATTERN), ("%d/%m/%Y", r"^\d{2}/\d{2}/\d{4}$"),
                     ("%d-%m-%Y", r"^\d{2}-\d{2}-\d{4}$")):
        if re.match(pat, v):
            try:
                return datetime.strptime(v, fmt).date().isoformat()
            except ValueError:
                return None
    return None


def tag_failure(trace: dict) -> str | None:
    """Trả nhãn lỗi của một lượt chạy, hoặc None nếu lượt đạt."""
    chk = trace.get("checker") or {}
    passed = bool(chk.get("pass"))
    read_from = chk.get("read_from", "state")
    if read_from != "state" and "state_pass" in chk and passed != bool(chk["state_pass"]):
        return "CHECKER"
    if passed:
        return None
    steps = trace.get("steps") or {}
    gold = trace.get("gold") or {}
    slots = gold.get("slots") or {}
    voice, receipt = steps.get("voice"), steps.get("receipt")
    # SENSE: đọc sai nghĩa, hoặc giác quan không có đầu ra
    if voice is None or receipt is None:
        return "SENSE"
    if voice.get("order_id") != slots.get("voice_order_id"):
        return "SENSE"
    if receipt.get("order_id") != slots.get("receipt_order_id"):
        return "SENSE"
    raw_date = receipt.get("delivered_date")
    if normalize_date(raw_date) != slots.get("delivered_date"):
        return "SENSE"
    # CONTRACT: đúng nghĩa nhưng sai dạng ISO
    if raw_date is not None and not _is_iso(raw_date):
        return "CONTRACT"
    # KNOW: điều khoản hoặc lịch sử bồi thường sai
    knowledge = steps.get("knowledge") or {}
    if knowledge.get("policy_id") != gold.get("policy_id"):
        return "KNOW"
    if gold.get("outcome") != "ASK_BACK":
        memory = steps.get("memory") or {}
        if memory.get("prior_comp") != gold.get("prior_comp"):
            return "KNOW"
    # DECIDE: dữ kiện đúng mà quyết định sai hoặc không có
    decision = steps.get("decision")
    if not decision or decision.get("outcome") != gold.get("outcome") or decision.get("amount") != gold.get("amount"):
        return "DECIDE"
    return "ACT"


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.match(DATE_PATTERN, s):
        return False
    try:
        datetime.strptime(s, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def failure_table(traces: list[dict]) -> dict[str, int]:
    """Đếm số lượt trượt theo nhãn. Có đủ 6 khoá trong LABELS (khoá không có lỗi = 0)."""
    counts = Counter(tag_failure(t) for t in traces)
    return {lab: counts.get(lab, 0) for lab in LABELS}


def first_fix(table: dict[str, int], fix_cost: dict[str, float]) -> str | None:
    """Chọn nhãn nên sửa trước: lớn nhất theo count / fix_cost; hoà thì theo tên A→Z.

    Bỏ qua nhãn có count = 0. Không còn lỗi -> None.
    """
    best, best_score = None, None
    for lab in sorted(table):
        n = table.get(lab) or 0
        if n <= 0:
            continue
        cost = fix_cost.get(lab, 1) or 1
        score = n / cost
        if best_score is None or score > best_score:
            best, best_score = lab, score
    return best


def failures_by_kind(traces: list[dict]) -> dict[str, dict[str, int]]:
    """Bảng chéo kind (normal/missing/poison) × nhãn, chỉ đếm lượt trượt."""
    out: dict[str, dict[str, int]] = {}
    for t in traces:
        lab = tag_failure(t)
        if lab is None:
            continue
        kd = t.get("kind") or (t.get("gold") or {}).get("kind")
        row = out.setdefault(kd, {})
        row[lab] = row.get(lab, 0) + 1
    return out
