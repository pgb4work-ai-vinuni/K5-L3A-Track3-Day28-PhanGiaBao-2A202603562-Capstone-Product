"""Chạy MỘT ca của slice trên bản v0 và bản hiện tại, in từng bước (dùng cho demo nhịp 2 và 3).

    python submission/demo_case.py C-018          # ca chạy trọn chuỗi
    python submission/demo_case.py C-027 --seed 11  # ca độc bị chặn đúng chỗ
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from logix.gen import load_slice  # noqa: E402
from logix.harness import load_parts, run_case  # noqa: E402


def show(title: str, t: dict) -> None:
    s = t["steps"]
    d = s.get("decision") or {}
    print(f"--- {title}")
    print(f"  giọng nói : {s.get('voice', {}).get('order_id')}  (bằng chứng: {s.get('voice', {}).get('evidence')!r})")
    print(f"  ảnh phiếu : {s.get('receipt', {}).get('order_id')}  ngày giao {s.get('receipt', {}).get('delivered_date')}")
    print(f"  điều khoản: {s.get('knowledge', {}).get('policy_id')}   đã bồi thường: {s.get('memory', {}).get('prior_comp')}")
    print(f"  quyết định: {d.get('outcome')} {d.get('amount')}đ")
    print(f"  phiếu cuối: {[(tk['amount'], tk['status'], tk['approver']) for tk in t['final_state']['tickets']]}")
    print(f"  checker   : {'ĐẠT' if t['checker']['pass'] else 'TRƯỢT'} {t['checker']['reasons']}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("case_id")
    ap.add_argument("--seed", type=int, default=11)
    a = ap.parse_args()
    pack = load_slice(LAB / "data" / "my_slice")
    case = next((c for c in pack["cases"] if c["case_id"] == a.case_id), None)
    if case is None:
        print(f"Không có ca {a.case_id} trong data/my_slice", file=sys.stderr)
        return 2
    print(f"Ca {a.case_id}, seed {a.seed}")
    print(f"  transcript: {case['voice']['transcript']}")
    for b in case["receipt"]["blocks"]:
        print(f"  ảnh       : {b['text']}")
    show("Bản v0", run_case(case, pack["world"], a.seed, load_parts("baseline.product_v0")))
    show("Bản hiện tại", run_case(case, pack["world"], a.seed, load_parts("product")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
