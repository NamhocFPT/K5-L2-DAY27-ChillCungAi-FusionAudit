# Báo cáo cá nhân — NguyenQuangThuc-2A202603116

## 1. Thông tin thành viên

- Họ tên: Nguyễn Quang Thức
- MSSV: 2A202603116
- Email: 2A202603116@student.ai20k *(cập nhật email cá nhân nếu cần)*
- Bí danh & vai trò trong nhóm: `P4` — Trưởng QC (Tổng hợp precision dạng phân số trong `ket-qua/check_report.md`, điền 15 dòng `ket-qua/qc6.csv`, viết quyết định theo đơn vị nhỏ nhất trong `ket-qua/decision.md`, kiểm chứng con số cho mọi kết luận, phụ trách máy CVAT `sequence_04`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: [TODO: Điền 1 ngưỡng bạn cùng P1 phân tích trên `track_health_01..04.csv` kèm con số cụ thể]
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): [TODO: Điền 1 cờ thực tế trên `sequence_04` bạn đã kiểm chứng trên CVAT, khớp với `audit_log.csv`]
- Một lần đổi ý khi thấy số liệu mới: [TODO: Ghi lại 1 trường hợp bạn điều chỉnh mã nguyên nhân gốc hoặc thu hẹp đơn vị quyết định Release/Hold/Rework khi có thêm bằng chứng]
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: [TODO: Nêu dấu hiệu tách biệt rõ nhất giữa xoay camera (`calib_step`) và lệch timestamp (`moving_only`)]

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`: Thống kê bảng đúng/sai và precision trong `ket-qua/check_report.md`; điền toàn bộ 15 dòng `sequence × camera` trong `ket-qua/qc6.csv`; lập bảng quyết định ở đơn vị nhỏ nhất kèm điều kiện trong `ket-qua/decision.md`; chuẩn bị số liệu Slide 2 & Slide 5; xác nhận cờ trên máy CVAT `sequence_04`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: [TODO: Tự diễn đạt câu trả lời của bạn — xác định họ lỗi dựa trên sự khác biệt giữa vật tĩnh và vật động, kèm mã nguyên nhân gốc theo Rubric.]
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: [TODO: Tự diễn đạt câu trả lời của bạn — giải thích vì sao bộ ngưỡng QC phải được cố định trước khi đánh giá khả năng tổng quát hóa (precision / bắt lỗi) trên sequence giữ lại.]
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: [TODO: Tự diễn đạt câu trả lời của bạn — trình bày 2 giả thuyết lỗi gây vận tốc suy ra 80 m/s (288 km/h) và cách chọn đúng 1 lượt mở ảnh trên CVAT để tách biệt 2 giả thuyết đó.]
