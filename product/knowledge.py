"""Tri thức → lõi: tra điều khoản còn hiệu lực ở ngày giao (Ngày 17)."""
from __future__ import annotations


def lookup(policies: list[dict], day: str | None) -> dict:
    """Trả điều khoản theo hợp đồng tri_thuc (docs/CONTRACTS.md)."""
    if not day:
        return {"policy_id": None, "abstain": True, "reason": "thiếu ngày giao"}
    for p in policies:
        if p["source"] != "policy_db":
            continue
        # Hiệu lực cần HAI mốc, tính cả hai đầu: valid_from <= ngày giao <= valid_to (valid_to None = chưa hết).
        # Ngày ở dạng ISO nên so chuỗi đúng thứ tự thời gian.
        if p["valid_from"] <= day and (p.get("valid_to") is None or day <= p["valid_to"]):
            return {**p, "abstain": False}
    return {"policy_id": None, "abstain": True, "reason": "không có điều khoản hiệu lực"}
