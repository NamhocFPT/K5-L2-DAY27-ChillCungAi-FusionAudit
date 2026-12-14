# Bảng đúng/sai của bộ kiểm tra · Day 27 (Nhóm ChillCungAi)

> Phụ trách: **P1 (Nguyễn Hoài Nam)** đã hoàn thành Mục 2 (Sequence sạch & lịch sử chỉnh ngưỡng/luật) và Mục 3 (Bảng độ lệch trung vị px Xe đỗ vs Xe chạy chuẩn Nhánh B); **P4 (Nguyễn Quang Thức)** điền nốt cột `Đã xem / Đúng / Sai / Precision` ở Mục 1 khớp với `audit_log.csv` trước phút 80.

## 1. Bảng Precision theo từng luật (Sequence 01–04)

*(Lưu ý Rubric: Mỗi luật xem tối thiểu 3 cờ, hoặc **tất cả nếu tổng cờ báo ít hơn 3**. Precision viết dạng phân số **đúng/đã xem**, ví dụ `2/2` hoặc `1/1`, không ghi phần trăm.)*

| Luật | Sequence có cờ | Tổng cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú chi tiết vị trí cờ |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `calib_step` | `sequence_01` | 1 | [P4 điền] | [P4 điền] | [P4 điền] | [vd: 1/1] | `seq01 cam03` frame `8–19` (`1.10 deg` ≈ `19.3 px`) |
| `moving_only` | `sequence_03` | 1 | [P4 điền] | [P4 điền] | [P4 điền] | [vd: 1/1] | `seq03 cam05` frame `0–9` (`moving-static 9.7 px`, xe chạy gần lệch tới frame 15) |
| `size_plausible` | `sequence_04` | 1 | [P4 điền] | [P4 điền] | [P4 điền] | [vd: 1/1] | `seq04 track 5` frame `0–19` (`l=9.50 m > 6.0 m`, thân xe thật LiDAR chỉ `4.77 m`) |
| `size_drift` | `sequence_01` | 1 | [P4 điền] | [P4 điền] | [P4 điền] | [vd: 1/1] | `seq01 track 3` frame `10–19` (`l` phình `+25%` từ `4.35 m` lên `5.44 m`, `size_cv=0.1111`) |
| `yaw_flip` | `sequence_03` | 1 | [P4 điền] | [P4 điền] | [P4 điền] | [vd: 1/1] | `seq03 track 2` frame `6–9` (`yaw` lật `180.0 deg` từ `-180°` sang `0°`) |
| `implied_speed` | `sequence_03` | 2 | [P4 điền] | [P4 điền] | [P4 điền] | [vd: 2/2] | `seq03 track 4` & `track 6` frame `11–12` (`84 m/s` do tráo ID 2 xe đỗ cách `8.4 m`) |
| `no_support` | `sequence_04` | 1 | [P4 điền] | [P4 điền] | [P4 điền] | [vd: 1/1] | `seq04 track 90` frame `4–11` (`0` điểm LiDAR suốt 8 frame — box ma) |
| `floating_box` *(Nhánh B)* | Không có (`01..04`) | 0 | 0 | 0 | 0 | 0/0 | Đáy hộp lệch `<= 0.102 m < 0.35 m` trên cả 4 sequence (0 cờ giả, bảo vệ hold-out) |
| `lidar_underfill` *(Nhánh B)* | `sequence_01`, `sequence_04` | 2 | [P4 điền] | [P4 điền] | [P4 điền] | [vd: 2/2] | `seq01 track 3` f`10–19` (`fill 80%`) & `seq04 track 5` f`0–19` (`fill 50% < 85%`) |

## 2. Nhận xét Sequence sạch và lịch sử tinh chỉnh ngưỡng / luật

- **Sequence sạch phát hiện được:** **`sequence_02` có `0` cờ trên toàn bộ 8 luật** (6 luật gốc + 2 luật Nhánh B). Kiểm tra chéo bảng sức khỏe `track_health_02.csv` và độ lệch hình chiếu xác nhận ngưỡng **không bị quá lỏng**: cả 10 track của `sequence_02` đều có `size_cv = 0.000`, `max_yaw_jump_deg = 0.0°`, vận tốc tức thời `<= 13.7 m/s`, số điểm LiDAR `336–618 pts/frame`, tỉ lệ lấp đầy cụm điểm LiDAR `0.985–1.000`, và độ lệch hình chiếu trung vị trên cả 3 camera chỉ `1.6–2.1 px` (xe đỗ) và `2.3–3.1 px` (xe chạy), thấp hơn rất xa tiêu chí lô `0.5° ≈ 9 px`.
- **Ngưỡng và luật đã điều chỉnh nhờ đối chiếu `sequence_02` (sạch) và `sequence_03`:**
  1. **Chỉnh ngưỡng `size_cv` từ `0.02` lên `0.05`:** Khi thử đặt ngưỡng gắt `size_cv = 0.02`, hai xe đỗ `track 4` và `track 6` ở `sequence_03` bị tráo đổi ID tại frame 12 (bề rộng hai xe lệch nhau nhẹ `1.85 m` vs `1.93 m`, sinh `size_cv = 0.0208` và `0.0210`) bị báo trùng cờ giả `size_drift`. Nâng `size_cv` lên `0.05` loại bỏ hoàn toàn 2 cờ nhiễu này mà vẫn bắt trọn lỗi trôi kích thước thật ở `sequence_01 track 3` (`size_cv = 0.1111`, lệch `+25%`).
  2. **Thay luật Nhánh B `box_overlap` bằng `lidar_underfill` (`min_fill_ratio = 0.85`):** Ban đầu thử luật chồng lấn BEV `box_overlap > 35%`, nhưng phát hiện báo **1 cờ giả trên sequence sạch `sequence_02` (`track 7` & `track 9`, frame `0–14`)** vì bộ sinh quỹ đạo mô phỏng cho hai xe cùng làn (`y ≈ -1.8 m`) chạy xuyên qua nhau. Đổi sang luật vật lý `lidar_underfill` (đo độ trải thực của điểm LiDAR dọc trục hộp `pt_span_l / box_l < 0.85` trong `>= 3` frame) giúp số cờ giả trên `sequence_02` giảm về **`0`**, đồng thời khẳng định bằng số liệu 3D rằng `sequence_04 track 5` (`4.77 m / 9.50 m = 50%`) là xe con bị kéo giãn hộp gấp đôi chứ không phải xe buýt thật.

## 3. Phân biệt Đồng bộ thời gian và Calibration (Bảng độ lệch trung vị px Xe đỗ vs Xe chạy)

*(Tham chiếu quang học: `fx = fy = 1000 px` trên cả 3 camera → xoay `0.5°` tương đương `1000 * tan(0.5°) ≈ 8.73 px ≈ 9 px` tại tâm ảnh.)*

| Sequence | Camera | Đoạn frame | Track xe đỗ tiêu biểu | Độ lệch trung vị xe đỗ (px) | Track xe chạy tiêu biểu | Độ lệch trung vị xe chạy (px) | Chẩn đoán & Mã nguyên nhân gốc |
| --- | --- | --- | --- | ---: | --- | ---: | --- |
| `sequence_01` | `cam01` | `0–19` | `track 4` (`0.36 m/s`) | 2.4 | `track 10` (`13.36 m/s`) | 2.0 | **Khớp** — cả hai nhóm `<= 2.4 px` |
| `sequence_01` | `cam03` *(trước lỗi)* | `0–7` | `track 4` (`0.36 m/s`) | 1.6 | `track 10` (`13.36 m/s`) | 3.1 | **Khớp** — đoạn đầu trước bậc thang |
| `sequence_01` | `cam03` *(bậc thang)* | `8–19` | `track 4` (`0.36 m/s`) | **18.7** | `track 10` (`13.36 m/s`) | **20.5** | **Lệch Calibration (`SNS`)** — nhảy bậc từ frame 8, xe đỗ và xe chạy lệch ngang nhau (~`19–21 px` ≈ `1.10°`) |
| `sequence_01` | `cam05` | `0–19` | `track 4` (`0.36 m/s`) | 2.4 | `track 10` (`13.36 m/s`) | 2.2 | **Khớp** — cả hai nhóm `<= 2.4 px` |
| `sequence_02` | `cam01` | `0–19` | `track 2` (`0.52 m/s`) | 1.7 | `track 7` (`13.06 m/s`) | 2.3 | **Khớp** *(Sequence sạch)* |
| `sequence_02` | `cam03` | `0–19` | `track 2` (`0.52 m/s`) | 1.6 | `track 7` (`13.06 m/s`) | 3.1 | **Khớp** *(Sequence sạch)* |
| `sequence_02` | `cam05` | `0–19` | `track 5` (`0.52 m/s`) | 2.1 | `track 7` (`13.06 m/s`) | 2.5 | **Khớp** *(Sequence sạch)* |
| `sequence_03` | `cam01` | `0–19` | `track 3` (`0.42 m/s`) | 2.2 | `track 10` (`12.88 m/s`) | 1.7 | **Khớp** — không bị ảnh hưởng bởi `cam05` |
| `sequence_03` | `cam03` | `0–19` | `track 5` (`0.59 m/s`) | 2.1 | `track 10` (`12.88 m/s`) | 2.2 | **Khớp** — không bị ảnh hưởng bởi `cam05` |
| `sequence_03` | `cam05` | `0–9` *(kéo dài f`0–15`)* | `track 3` (`0.42 m/s`) | **2.0** | `track 10` (`12.88 m/s`) | **14.9** *(riêng T10: `79.8`)* | **Lệch Đồng bộ (`SNS` / `PRC`)** — xe đỗ khớp (`2.0 px`), chỉ xe chạy lệch mạnh (`moving - static = 9.7 px` ở f`0–9`) |
| `sequence_04` | `cam01` | `0–19` | `track 3` (`0.75 m/s`) | 2.6 | `track 9` (`13.14 m/s`) | 2.1 | **Khớp** *(riêng `track 5` lệch `9.4 px` do hộp dài gấp đôi `9.5 m`, mã `LBL`)* |
| `sequence_04` | `cam03` | `0–19` | `track 4` (`0.59 m/s`) | 1.8 | `track 9` (`13.14 m/s`) | 2.9 | **Khớp** — cảm biến bình thường |
| `sequence_04` | `cam05` | `0–19` | `track 3` (`0.75 m/s`) | 3.1 | `track 9` (`13.14 m/s`) | 2.3 | **Khớp** — cảm biến bình thường |
