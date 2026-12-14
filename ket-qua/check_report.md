# Bảng đúng/sai của bộ kiểm tra · Day 27 (Nhóm ChillCungAi)

> Phụ trách chính: **P4 (Nguyễn Quang Thức)** tổng hợp precision từ `flags_01..04.csv` & `audit_log.csv`; **P1 (Nguyễn Hoài Nam)** điền bảng phân biệt Calibration vs Đồng bộ và ghi chú chỉnh ngưỡng.
> Lưu ý Rubric: Mỗi luật xem tối thiểu 3 cờ (hoặc tất cả nếu ít hơn 3). Precision bắt buộc viết dạng phân số **đúng/đã xem** (ví dụ `3/4`), không ghi phần trăm đơn lẻ.

## 1. Bảng Precision theo từng luật (Sequence 01–04)

| Luật | Sequence có cờ | Tổng cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `calib_step` | [TODO-T3] | 0 | 0 | 0 | 0 | 0/0 | [TODO-T3] |
| `moving_only` | [TODO-T3] | 0 | 0 | 0 | 0 | 0/0 | [TODO-T3] |
| `size_plausible` | [TODO-T3] | 0 | 0 | 0 | 0 | 0/0 | [TODO-T3] |
| `size_drift` | [TODO-T3] | 0 | 0 | 0 | 0 | 0/0 | [TODO-T3] |
| `yaw_flip` | [TODO-T3] | 0 | 0 | 0 | 0 | 0/0 | Sinh ra từ hàm `size_drift` khi yaw nhảy > `yaw_jump_deg` |
| `implied_speed` | [TODO-T3] | 0 | 0 | 0 | 0 | 0/0 | [TODO-T3] |
| `no_support` | [TODO-T3] | 0 | 0 | 0 | 0 | 0/0 | [TODO-T3] |

*(Nếu mở rộng Nhánh B, bổ sung thêm 2 dòng cho 2 luật tự viết ở bảng trên.)*

## 2. Nhận xét Sequence sạch và lịch sử tinh chỉnh ngưỡng

- Sequence sạch (hoặc ít cờ nhất) phát hiện được: [TODO-T3: ghi rõ sequence nào không có cờ hoặc báo cờ giả, và đánh giá ngưỡng có quá lỏng hay vừa đủ]
- Ngưỡng đã điều chỉnh vì sequence sạch (nếu có): [TODO-T3: ghi rõ ngưỡng trước -> ngưỡng sau và số cờ giả giảm được]

## 3. Phân biệt Đồng bộ thời gian và Calibration (Bảng độ lệch trung vị px Xe đỗ vs Xe chạy)

*(0,5 độ xoay camera tương đương khoảng 9 px tại tâm ảnh với fx = fy = 1000 px)*

| Sequence | Camera | Đoạn frame | Track xe đỗ (tốc độ <= ngưỡng) | Độ lệch trung vị xe đỗ (px) | Track xe chạy (tốc độ > ngưỡng) | Độ lệch trung vị xe chạy (px) | Chẩn đoán (Khớp / Calib `SNS` / Đồng bộ `SNS-PRC`) |
| --- | --- | --- | --- | ---: | --- | ---: | --- |
| `sequence_01` | `cam01` / `cam03` / `cam05` | [TODO-T3] | [TODO-T3] | 0.0 | [TODO-T3] | 0.0 | [TODO-T3] |
| `sequence_02` | `cam01` / `cam03` / `cam05` | [TODO-T3] | [TODO-T3] | 0.0 | [TODO-T3] | 0.0 | [TODO-T3] |
| `sequence_03` | `cam01` / `cam03` / `cam05` | [TODO-T3] | [TODO-T3] | 0.0 | [TODO-T3] | 0.0 | [TODO-T3] |
| `sequence_04` | `cam01` / `cam03` / `cam05` | [TODO-T3] | [TODO-T3] | 0.0 | [TODO-T3] | 0.0 | [TODO-T3] |
