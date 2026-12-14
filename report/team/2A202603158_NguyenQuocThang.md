# Báo cáo cá nhân — NguyenQuocThang-2A202603158

## 1. Thông tin thành viên

- Họ tên: Nguyễn Quốc Thắng
- MSSV: 2A202603158
- Email: 2A202603158@student.ai20k *(cập nhật email cá nhân nếu cần)*
- Bí danh & vai trò trong nhóm: `P3` — Trưởng nhật ký kiêm Điều phối (Độc quyền ghi `ket-qua/audit_log.csv` quản lý ngân sách 30 lượt mở ảnh, canh giờ 2 mốc khóa, tổng hợp `report/team/group_report.md`, dựng 5 slide `ket-qua/present.pdf`, phụ trách máy CVAT `sequence_03`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: [TODO: Điền 1 ngưỡng bạn góp ý/rà soát từ bảng `track_health` kèm con số làm căn cứ]
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): [TODO: Điền 1 cờ thực tế trên `sequence_03` bạn đã xem và ghi vào `audit_log.csv`]
- Một lần đổi ý khi thấy số liệu mới: [TODO: Ghi lại 1 quyết định phân bổ lại lượt mở ảnh hoặc đổi nhận định sau khi xem dữ liệu thực tế]
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: [TODO: Nêu dấu hiệu dựa trên xe đỗ vs xe chạy và tính chất bậc thang theo frame]

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`: Quản lý và trực tiếp ghi toàn bộ các dòng trong `ket-qua/audit_log.csv` (đảm bảo `<= 30` lượt tổng, `<= 3` lượt/track, `<= 10` lượt/seq, đủ `track_id`, `reason`, `finding`); biên soạn `report/team/group_report.md` và xuất 5 slide `ket-qua/present.pdf`; xác nhận cờ trên máy CVAT `sequence_03`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: [TODO: Tự diễn đạt câu trả lời của bạn — chỉ ra bản chất lỗi theo mối liên hệ giữa vận tốc vật thể và độ trễ thời gian, kèm mã nguyên nhân gốc chuẩn.]
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: [TODO: Tự diễn đạt câu trả lời của bạn — nêu lý do ngăn chặn việc tinh chỉnh ngưỡng theo đáp án tập kiểm tra và mô phỏng đúng quy trình QC lô mới ngoài thực tế.]
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: [TODO: Tự diễn đạt câu trả lời của bạn — nêu 2 nguyên nhân khả dĩ ở nhãn/quy trình và cách dùng đúng 1 lượt mở ảnh tại thời điểm nhảy vận tốc để xác định.]
