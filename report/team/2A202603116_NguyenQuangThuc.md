# Báo cáo cá nhân — NguyenQuangThuc-2A202603116

## 1. Thông tin thành viên

- Họ tên: Nguyễn Quang Thức
- MSSV: 2A202603116
- Email: 2A202603116@student.ai20k
- Bí danh & vai trò trong nhóm: `P4` — Trưởng QC (Tổng hợp precision dạng phân số trong `ket-qua/check_report.md`, điền 15 dòng `ket-qua/qc6.csv`, viết quyết định theo đơn vị nhỏ nhất trong `ket-qua/decision.md`, kiểm chứng con số cho mọi kết luận, phụ trách máy CVAT `sequence_04`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: cùng P1 chọn `size_cv: 0.05`. Phần lớn 40 track có `size_cv = 0`; các điểm lệch gồm `0.0208`, `0.0210` và `0.1111`, trong đó `sequence_01/track 3 = 0.1111` là trôi kích thước rõ. Ngưỡng `0.05` giúp bỏ nhiễu nhỏ và vẫn bắt lỗi lớn.
- Một cờ đã xem trên CVAT: `sequence_04`, Task 18, `track 5`, frame `0–19`, camera `cam01`, luật `size_plausible`. Cờ đúng: cuboid có `l=9.50 m`, vượt khoảng kích thước xe; điểm LiDAR chỉ phủ khoảng `4.77/9.50 = 50%`, cho thấy hộp bị kéo dài.
- Một lần đổi ý khi thấy số liệu mới: ban đầu có thể xem `lidar_underfill` là thiếu điểm cảm biến, nhưng khi đối chiếu cuboid trên CVAT và kích thước `9.50 m` so với span LiDAR `4.77 m`, xác định nguyên nhân chính là lỗi label (`LBL`). Vì vậy thu hẹp quyết định về `track 5, sequence_04, frame 0–19` thay vì giữ cả sequence ở trạng thái Hold.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: nếu cả xe đỗ và xe chạy cùng lệch gần như nhau thì nghiêng về calibration; nếu xe đỗ vẫn khớp nhưng xe chạy lệch rõ thì nghiêng về lệch timestamp/synchronization.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`: Thống kê bảng đúng/sai và precision trong `ket-qua/check_report.md`; điền toàn bộ 15 dòng `sequence × camera` trong `ket-qua/qc6.csv`; lập bảng quyết định ở đơn vị nhỏ nhất kèm điều kiện trong `ket-qua/decision.md`; chuẩn bị số liệu Slide 2 & Slide 5; xác nhận cờ trên máy CVAT `sequence_04`.
- Kết quả QC6: `Release` cho các camera sạch; `Hold` cho `sequence_01/cam03`, `sequence_03/cam05` và các cờ hold-out `sequence_05`; `Rework` cho lỗi nhãn ở `sequence_01/track 3`, `sequence_03/track 2/4/6` và `sequence_04/track 5`. Mỗi dòng Hold/Rework có số liệu và điều kiện mở lại.
- Bằng chứng trình bày: tạo [Slide 5 P4](slide5_p4.html), tóm tắt quyết định Release/Hold/Rework theo camera, track và đoạn frame nhỏ nhất; không Release toàn bộ khi vẫn còn lỗi cục bộ hoặc hold-out chưa xác nhận.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Khả năng cao là lệch đồng bộ thời gian, vì xe đỗ vẫn khớp còn xe chạy bị lệch. Mã nguyên nhân phù hợp là `SNS` hoặc `PRC`; trong QC này ưu tiên `SNS` nếu bằng chứng nằm ở cảm biến/thời gian camera.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Phải khóa ngưỡng trước để sequence 05 là một phép đánh giá độc lập. Nếu sửa ngưỡng sau khi xem hold-out, nhóm có thể làm giảm cờ sai hoặc tăng cờ đúng theo dữ liệu đã thấy, khiến precision và khả năng bắt lỗi không còn khách quan.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai khả năng là (1) tráo/đổi `track_id` giữa hai xe ở hai frame liên tiếp, hoặc (2) cuboid/nhãn bị nhảy vị trí thật. Chọn một lượt mở tại frame đầu và frame ngay sau cờ, bật cùng camera và đối chiếu ID, vị trí cuboid với điểm LiDAR: nếu cuboid nhảy sang xe khác là lỗi ID; nếu vẫn cùng xe nhưng hộp nhảy khỏi điểm LiDAR là lỗi label/annotation.
