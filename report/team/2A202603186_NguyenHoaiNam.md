# Báo cáo cá nhân — NguyenHoaiNam-2A202603186

## 1. Thông tin thành viên

- Họ tên: Nguyễn Hoài Nam
- MSSV: 2A202603186
- Email: 187205486+NamhocFPT@users.noreply.github.com
- Bí danh & vai trò trong nhóm: `P1` — Trưởng guideline (Phân tích phân bố `track_health_01..04.csv`, chốt ngưỡng `ket-qua/thresholds.yaml`, phân tích tách Calibration vs Đồng bộ, phụ trách máy CVAT `sequence_01`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: [TODO: Điền 1–2 ngưỡng bạn chốt trong `thresholds.yaml` kèm con số phân bố từ `track_health_01..04.csv`]
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): [TODO: Điền 1 cờ thực tế trên `sequence_01` bạn đã xem, khớp với `audit_log.csv`]
- Một lần đổi ý khi thấy số liệu mới: [TODO: Ghi lại 1 tình huống đổi nhận định hoặc chỉnh lại ngưỡng sau khi đối chiếu sequence sạch / số đo px]
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: [TODO: Nêu dấu hiệu so sánh độ lệch px của xe đỗ và xe chạy trên cùng camera, cùng đoạn frame]

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`: Chốt 6 ngưỡng kèm `# lý do:` trong `ket-qua/thresholds.yaml`; ghi nhận T1 trong `TEAM.md`; bảng so sánh độ lệch px xe đỗ vs xe chạy trong `ket-qua/check_report.md`; nội dung Slide 1 & Slide 3 trong `ket-qua/present.pdf`; xác nhận cờ trên máy CVAT `sequence_01`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: [TODO: Tự diễn đạt câu trả lời của bạn — gợi ý kiểm tra: hiện tượng chỉ vật chuyển động bị lệch trong khi vật đứng yên vẫn khớp phản ánh lỗi nào giữa đồng bộ thời gian vs calibration, và gắn mã gốc nào trong `SNS` / `PRC`?]
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: [TODO: Tự diễn đạt câu trả lời của bạn — gợi ý kiểm tra: vai trò của tập hold-out trong kiểm định độc lập, tránh data leakage / overfitting ngưỡng vào tập kiểm tra.]
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: [TODO: Tự diễn đạt câu trả lời của bạn — gợi ý kiểm tra: xét khả năng đổi/nhầm `track_id` (ID switch) giữa 2 xe ở xa nhau hoặc nối track qua khoảng mất frame / nhảy vị trí hộp 3D, và cách mở đúng 1 frame trên CVAT để phân biệt.]
