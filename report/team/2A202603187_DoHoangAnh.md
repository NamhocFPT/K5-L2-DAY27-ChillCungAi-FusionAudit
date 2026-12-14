# Báo cáo cá nhân — DoHoangAnh-2A202603187

## 1. Thông tin thành viên

- Họ tên: Đỗ Hoàng Anh
- MSSV: 2A202603187
- Email: 2A202603187@student.ai20k *(cập nhật email cá nhân nếu cần)*
- Bí danh & vai trò trong nhóm: `P2` — Người chạy lệnh (Chạy `labkit --health`, `fusion_checks_l2.py`, cập nhật cột `checked/correct` trong `flags_01..04.csv`, khóa tag `lock-d27`, chạy hold-out `sequence_05`, phụ trách máy CVAT `sequence_02` & `sequence_05`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: [TODO: Điền 1 ngưỡng bạn tham gia đề xuất/kiểm chứng khi chạy `track_health_01..04.csv` kèm con số cụ thể]
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): [TODO: Điền 1 cờ thực tế trên `sequence_02` (hoặc `sequence_05`) bạn đã mở xem, khớp với `audit_log.csv`]
- Một lần đổi ý khi thấy số liệu mới: [TODO: Ghi lại 1 lần bạn thay đổi phán đoán sau khi chạy lại bộ luật hoặc mở CVAT đối chiếu]
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: [TODO: Nêu dấu hiệu đối chiếu xe đỗ và xe chạy theo thời gian / vận tốc]

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`: Sinh `ket-qua/track_health_01..04.csv` và `ket-qua/flags_01..04.csv`; điền trạng thái `checked`/`correct` khớp với nhật ký; kiểm mốc `labkit --checkpoint` và khóa Git tag `lock-d27`; chạy 1 lần xuất `ket-qua/flags_holdout.csv` và cung cấp số liệu Slide 4.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: [TODO: Tự diễn đạt câu trả lời của bạn — phân tích vì sao xe đứng yên không bị ảnh hưởng còn xe di chuyển lại trễ/lệch hình chiếu, và chọn mã nguyên nhân gốc phù hợp.]
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: [TODO: Tự diễn đạt câu trả lời của bạn — giải thích ý nghĩa của tag `lock-d27` đối với tính khách quan của bộ luật QC trên lô dữ liệu chưa từng thấy.]
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: [TODO: Tự diễn đạt câu trả lời của bạn — nêu 2 nguyên nhân gây nhảy tâm cuboid đột ngột giữa 2 frame liên tiếp và chọn frame/camera nào cần mở trong 1 lượt để kết luận.]
