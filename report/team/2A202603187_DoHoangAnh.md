# Báo cáo cá nhân — DoHoangAnh-2A202603187

## 1. Thông tin thành viên

- Họ tên: Đỗ Hoàng Anh
- MSSV: 2A202603187
- Email: dohoanganh92004@gmail.com
- Bí danh & vai trò trong nhóm: `P2` — Người chạy lệnh (Chạy `labkit --health`, `fusion_checks_l2.py`, cập nhật cột `checked/correct` trong `flags_01..04.csv`, khóa tag `lock-d27`, chạy hold-out `sequence_05`, phụ trách máy CVAT `sequence_02` & `sequence_05`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Tôi tạo bảng `track_health_01..04.csv` để P1 chốt ngưỡng và kiểm chứng `yaw_jump_deg = 120`: trong 41 track, 40 track có `max_yaw_jump_deg = 0°`, chỉ `sequence_03` track 2 là `180°`, nên 120° tách rõ hai nhóm. Với bộ ngưỡng đã chốt, `flags_01..04.csv` có lần lượt 3, 0, 4 và 3 cờ.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_02` không có cờ nào, nên tôi mở điểm có độ lệch lớn nhất để kiểm tra ngưỡng có quá lỏng không: `sequence_02`, frame 10, track 8, `cam03` (18.7 px). Tôi thấy box lệch lên trên và sang phải một ít, khớp hướng với số đo (lên 14 px, phải 12 px). Xe này chỉ cách 4.4 m và box tràn ra ngoài mép dưới ảnh, còn xe đỗ track 2, 4, 6 trong cùng ảnh chỉ lệch 1–1.5 px. Vì vậy tôi không kết luận đây là lỗi calibration, và việc không có cờ ở điểm này là hợp lý. Ở `sequence_05`, tôi xác nhận cờ `calib_step` `cam01` là **đúng**: frame 11 box chỉ lệch vài px, sang frame 12 cả xe đỗ track 4 và xe chạy track 7 đều lệch rõ. Số đo trung vị xe đỗ tăng từ 2.7 lên 13.5 px, xe chạy từ 2.8 lên 11.4 px, nên đây là lỗi calibration (`SNS`).
- Một lần đổi ý khi thấy số liệu mới: Khi mở `sequence_02` ở frame 0, tôi thấy box track 7 và track 9 lồng vào nhau (chồng 65%, tâm cách 1.28 m) nên nghi có lỗi nhãn. Số liệu LiDAR ở frame 19 cho thấy hai cụm điểm tách hẳn (362 và 366 điểm, 0 điểm chung), nên tôi đổi nhận định: đây là 2 xe riêng, không phải một xe bị gán hai box. Việc hai xe chồng nhau ở frame 0–17 có thể do dữ liệu mô phỏng, nhưng chưa được coach xác nhận.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So độ lệch của xe đỗ và xe chạy trên cùng camera, cùng đoạn frame. Ở `sequence_02`, trung vị theo từng camera và nửa đoạn là 1.5–2.2 px với xe đỗ và 1.8–3.6 px với xe chạy; hai nhóm đều thấp và gần nhau, nên tôi chưa thấy dấu hiệu của lỗi nào trong hai loại này.

## 3. Bằng chứng

- `ket-qua/track_health_01..04.csv`: chạy `labkit --health` cho 4 sequence (commit `dd5494f`).
- `ket-qua/flags_01..04.csv`: chạy `fusion_checks_l2.py` với ngưỡng nhóm đã chốt (commit `3842f50`).
- Máy CVAT `sequence_02`: xem frame 0 (track 7 và 9), frame 10 `cam03` (track 8) và frame 11 `cam05` (track 1).
- `ket-qua/flags_holdout.csv`: chạy đúng một lần trên `sequence_05` sau tag `lock-d27` (commit `5fb2171`), được 3 cờ; tôi xem trên CVAT frame 11 và 12 `cam01`, frame 14 và 15 `cam05`, kết luận 3/3 cờ đúng: lệch calibration `cam01` frame 12–19 (`SNS`) và tráo ID giữa track 3 và track 8 từ frame 15 (`LBL`, 2 cờ cùng một lỗi).
- Sử dụng AI: có dùng AI để tính số liệu từ tệp dữ liệu, giải thích kết quả và soạn nháp mục 2–3; không đưa ảnh vào AI. Tôi đối chiếu gợi ý bằng cách tự mở các vị trí trên trong CVAT.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Nhiều khả năng do lệch đồng bộ thời gian giữa camera và LiDAR. Xe đứng yên không thay đổi vị trí nên không bị ảnh hưởng, còn xe chạy đã di chuyển trong khoảng thời gian lệch nên bị lệch hình chiếu. Mã nguyên nhân: `SNS` (cũng chấp nhận `PRC`).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để đảm bảo đánh giá khách quan trên dữ liệu chưa từng thấy, tránh điều chỉnh ngưỡng theo kết quả test. Tag `lock-d27` đánh dấu phiên bản bộ luật QC đã được cố định.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Có thể do (1) gán nhầm ID giữa hai xe hoặc (2) đặt sai tâm cuboid. Tôi mở một lượt ở frame ngay sau cú nhảy, trên camera nhìn rõ xe nhất, rồi đối chiếu ID và vị trí cuboid với frame trước trong `labels.json`: nếu box ôm đúng một xe khác thì là nhầm ID, nếu box nằm lệch khỏi xe hoặc ở chỗ trống thì là đặt sai tâm cuboid.
