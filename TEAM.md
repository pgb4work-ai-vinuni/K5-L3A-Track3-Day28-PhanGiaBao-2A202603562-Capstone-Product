# Người làm và phân công · Day 28 Track 3 (làm cá nhân)

- Hình thức: **làm cá nhân** 
- Người làm: Phan Gia Bảo · MSHV 2A202603562 · lớp K5-L3A
- Mã (ghi giống hệt trong `TEAM.txt`): PHANGIABAO

| Họ và tên | MSHV | Vai | Phần việc |
| --- | --- | --- | --- |
| Phan Gia Bảo | 2A202603562 | P1 | starter/contracts.py |
| Phan Gia Bảo | 2A202603562 | P2 | starter/full_chain.py, starter/compare.py |
| Phan Gia Bảo | 2A202603562 | P3 | starter/attribution.py |
| Phan Gia Bảo | 2A202603562 | P4 | product/*.py (sửa B1–B5) |
| Phan Gia Bảo | 2A202603562 | P5 | starter/readiness.py, READINESS.md, DEMO_SCRIPT.md |

| Mã | Vai | Chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Hợp đồng | CP1 (15–55′) | `starter/contracts.py`; mỗi ranh giới có ca đúng, thiếu, độc |
| P2 | Đo | CP2, CP4 so cặp | `starter/full_chain.py`, `starter/compare.py`; mọi số có k, n, CI |
| P3 | Quy lỗi | CP3 (90–125′) | `starter/attribution.py`; bảng nhãn trước/sau, lý do chọn chỗ sửa |
| P4 | Sửa sản phẩm | CP4 (125–170′) | `product/*.py`; mỗi lỗi một commit, chạy lại `all` sau mỗi lỗi |
| P5 | Hồ sơ, demo, giữ giờ | CP0, CP5, CP6 | `starter/readiness.py`, `READINESS.md`, `DEMO_SCRIPT.md`; giữ giờ và tag |

Làm cá nhân nên một người giữ cả 5 vai. Không có người thứ hai đọc lại diff ở CP4: mỗi lần sửa phải qua `python run.py check CP4` và `python run.py all` trước khi commit. Chỉ có một tệp phân tích cá nhân: `submission/INDIVIDUAL/2A202603562.md`. Chữ số cuối MSHV là 2 → lát cắt `new_policy` (B3).
