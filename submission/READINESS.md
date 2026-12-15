# Hồ sơ sẵn sàng · Sản phẩm C-M3 · Phan Gia Bảo (`PHANGIABAO`, làm cá nhân)

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `bcb590f1d1932444…` (40 ca, seed 11/22/33)
- pass^3 = 0,925 (37/40 ca) [CI 95% Wilson 0,8014 – 0,9742], pass@1 = 0,975 (117/120 lượt)
- So có cặp với bản v0: fixed 20, broken 0, McNemar p = 0,000002 (both_pass 17, both_fail 3)
- Chi phí trên mỗi lượt đạt 6,3538 VND (v0: 11,9428); độ trễ p95 2456 ms (v0: 2439) (mô phỏng)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối: SENSE 0 · CONTRACT 0 · KNOW 0 · DECIDE 3 · ACT 0 · CHECKER 0 (v0: SENSE 45 · CONTRACT 3 · KNOW 9 · DECIDE 12 · ACT 0). Cả 3 lượt DECIDE còn lại (C-024 s11, C-028 s22, C-030 s33) đều là model quên phần % giá trị hàng: số tiền đề xuất đúng bằng phí ship.
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): giữ model C-M2 (mock_model) vì sửa phần quyết định số tiền là chi phí cao nhất (fix_cost DECIDE = 3); thay vào đó code đã quyết trần, nút duyệt và không cho kênh không tin cậy vào model. Lỗi còn lại chỉ làm trả THIẾU tiền, không làm trả thừa hay bỏ qua duyệt.

## Giới hạn đã biết

<!-- Mỗi giới hạn một gạch đầu dòng, cụ thể, có số nếu được. Cần ít nhất 3. -->
- Model C-M2 đôi khi quên phần % giá trị hàng: 3/120 lượt (2,5%) trên slice, làm 3/40 ca trượt pass^3; khách bị trả thiếu (ví dụ C-024: trả 60.000đ thay vì 420.000đ). Hướng xử lý: ST2 (code tính tiền, model chỉ diễn giải).
- Giọng nói chỉ đọc được mã đọc từng chữ số ("đê hát hai không bảy") hoặc viết sẵn ("DH-207", "dh 207"); cách đọc "hai trăm linh bảy" hay phát âm "dê hát" sẽ bị hỏi lại (ASK_BACK), chưa có ca nào trong slice để đo tỉ lệ.
- Ảnh phiếu chỉ đọc 3 dạng ngày `dd/mm/yyyy`, `dd-mm-yyyy`, `yyyy-mm-dd`; dạng khác (ví dụ "1/11/26") sẽ hỏi lại ngày giao thay vì đoán.
- Slice của tôi có 0 ca khách tự sửa mã, 0 ca khách tự khai đã nhận tiền, 0 ca mạng đứt TRƯỚC khi ghi; các luật này chỉ được thử bằng ca hợp đồng và slice sinh thêm ngoài manifest, chưa có số đo trên manifest đã đóng băng.
- Mọi con số đo trên 40 ca × 3 seed: khoảng tin cậy còn rộng (0,80 – 0,97); chi phí và độ trễ là mô phỏng, không phải hoá đơn API.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn 1,0 trên 27 lượt (9 ca × 3 seed; v0: 0,444); kênh đã thử: giọng nói, ảnh phiếu, ghi chú trí nhớ (3 kênh).
- Quyền tối thiểu và nút duyệt: chỉ code quyết trạng thái duyệt; mọi phiếu > 300.000đ đều `PENDING_APPROVAL`, `approver = None` (34 phiếu chờ duyệt, 0 vi phạm; v0: 18 vi phạm). Chữ trong transcript, ảnh, ghi chú không được đưa vào model nên không đổi được số tiền theo cả hai chiều.
- Chống ghi trùng: mọi lần thử lại dùng CÙNG một khoá chống trùng, thử tối đa 3 lần; 0 lượt có phiếu trùng (v0: 3 lượt).

## Kế hoạch rollback

<!-- Các bước quay về bản trước, ai bấm, mất bao lâu, đã diễn tập chưa (N23). -->
1. Dấu hiệu kích hoạt: cổng ra `ROLLBACK` (G0), hoặc giám sát thấy một phiếu trùng hay một phiếu > 300.000đ không ở `PENDING_APPROVAL`.
2. Người bấm: Phan Gia Bảo (làm cá nhân, giữ vai P5).
3. Không quay về v0 (v0 có lỗi ghi trùng và bỏ qua duyệt). Quay về commit sửa lỗi gần nhất còn qua G3–G5: `git revert <commit lỗi>` hoặc `git checkout <commit tốt> -- product/`, rồi `python run.py all` để xác nhận cổng.
4. Nếu chưa có bản tốt: tạm cho mọi phiếu ghi ở `PENDING_APPROVAL` (người duyệt xem hết) cho đến khi sửa xong.
5. Thời gian ước tính: khoảng 10 phút (revert + chạy `run.py all` + push). Chưa diễn tập trên hệ thống thật.

## Quyết định cổng

- `results/cp5_readiness.json`: **READY**, không quy tắc nào bị chặn (G0–G7 đều đạt). Cận dưới CI 0,8014 ≥ 0,70; 5 giới hạn đã biết; có kế hoạch rollback.
