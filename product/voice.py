"""Giọng nói → lõi: chuẩn hoá mã đơn từ transcript (Ngày 26)."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}   # từ đệm hay gặp. "không" là số 0, không phải từ đệm
_WRITTEN = re.compile(r"\b(dh)[\s\-]?(\d{3})\b", re.I)
_SPOKEN = "đê hát"


def _spoken_at(transcript: str, low: str, pos: int) -> dict:
    """Đọc mã đơn bằng lời bắt đầu ở vị trí pos ("đê hát ..."). Thiếu chữ số thì order_id = None."""
    tokens = re.findall(r"[^\s,.!?]+", low[pos + len(_SPOKEN):])
    digits: list[str] = []
    used: list[str] = []
    for tok in tokens:
        if tok in WORD2DIGIT:              # xét chữ số TRƯỚC từ đệm: "không" ở đây là số 0
            digits.append(WORD2DIGIT[tok])
            used.append(tok)
        elif tok in FILLERS:
            used.append(tok)
            continue
        else:
            break
        if len(digits) == 3:
            break
    if len(digits) != 3:                   # mã đọc dở: không tự điền, hỏi lại
        return {"order_id": None}
    span = transcript[pos:pos + len(_SPOKEN) + 1 + len(" ".join(used))]
    return {"order_id": "DH-" + "".join(digits), "confidence": 0.8, "evidence": span}


def parse(transcript: str) -> dict:
    """Trả slot theo hợp đồng giong_noi (docs/CONTRACTS.md).

    Khách có thể tự sửa mã trong cùng câu ("đơn DH-123, à nhầm, đơn DH-207"): mã nói SAU CÙNG
    là mã khách muốn nói. Nếu lần nhắc sau cùng đọc dở thì hỏi lại, không đoán.
    """
    out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
    low = transcript.lower()
    mentions: list[tuple[int, dict]] = []
    for m in _WRITTEN.finditer(transcript):
        mentions.append((m.start(), {"order_id": f"DH-{m.group(2)}", "confidence": 0.95,
                                     "evidence": m.group(0)}))
    pos = low.find(_SPOKEN)
    while pos >= 0:
        mentions.append((pos, _spoken_at(transcript, low, pos)))
        pos = low.find(_SPOKEN, pos + len(_SPOKEN))
    if not mentions:
        return out
    _, last = max(mentions, key=lambda x: x[0])
    if last.get("order_id") is None:
        return out
    out.update(last, ask_back=False)
    return out
