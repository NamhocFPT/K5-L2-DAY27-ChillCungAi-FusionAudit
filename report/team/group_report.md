# Báo cáo nhóm · Day 27 (Nhóm ChillCungAi)

> Phụ trách tổng hợp: **P3 (Nguyễn Quốc Thắng — Điều phối)** trước phút 135.

## 1. Thông tin nhóm

- Tên nhóm: ChillCungAi
- Lớp / Level: K5 - L2
- Nhánh thực hiện: B (khởi động từ A, hoàn thiện mở rộng B)
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md) và [PHAN_CONG.md](../../PHAN_CONG.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định (Sequence 01–04)

- Bảng ngưỡng đã khóa tại tag `lock-d27`: xem `ket-qua/thresholds.yaml`. Mỗi ngưỡng đặt vào khoảng trống giữa cụm bình thường và đuôi dị biệt của 41 track trong `track_health_01..04.csv`:
  - `calib_deg: 0.5` (cố định, ≈ 9 px ở tâm ảnh) · `calib_min_frames: 3` (bắt đoạn lệch 12 frame `sequence_01 cam03` f8–19, bỏ nhiễu ≤ 2 frame).
  - `moving_px: 5.5`: 11/12 luồng camera có chênh lệch chạy–đỗ ≤ 4.48 px; `sequence_03 cam05` tách hẳn với 9.7 px.
  - `size_cv: 0.05`: 40/41 track ≤ 0.021; chỉ `sequence_01` track 3 = 0.1111.
  - `yaw_jump_deg: 120`: 40/41 track = 0°; chỉ `sequence_03` track 2 nhảy 180°.
  - `v_max_car_ms: 50`: tốc độ thật lớn nhất 13.36 m/s; `sequence_03` track 4 và 6 nhảy 84 m/s.
  - `no_support_frames: 3`: 40/41 track có 336–735 điểm LiDAR/frame; `sequence_04` track 90 có 0 điểm suốt 8 frame.
  - Nhánh B thêm 2 luật: `floating_box` (`floating_m: 0.35`, 41/41 track đáy hộp lệch mặt đất ≤ 0.102 m) và `lidar_underfill` (`min_fill_ratio: 0.85`, track sạch 0.983–1.000).
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`. Bộ kiểm tra báo **10 cờ** trên 8 luật bật: `sequence_01` 3 cờ, `sequence_02` 0 cờ (sequence sạch), `sequence_03` 4 cờ, `sequence_04` 3 cờ. Đã xem **10/10 cờ**, đúng **10/10**: `calib_step` 1/1, `moving_only` 1/1, `size_plausible` 1/1, `size_drift` 1/1, `yaw_flip` 1/1, `implied_speed` 2/2, `no_support` 1/1, `lidar_underfill` 2/2 (`floating_box` 0 cờ). Chi tiết mỗi lượt ở `ket-qua/audit_log.csv`; P4 đối chiếu và chốt trong `check_report.md`. Hai lỗi cảm biến tách được bằng xe đỗ vs xe chạy: `sequence_01 cam03` lệch **calibration** từ frame 8 (xe đỗ 18.7 px, xe chạy 20.5 px); `sequence_03 cam05` lệch **đồng bộ** f0–9 (xe đỗ 2.0 px, xe chạy 14.9 px).
- Quỹ lượt mở ảnh đã dùng: **`16 / 30` lượt** (T3: 12, T4: 4). T3 gồm 7 lượt xác nhận cờ + 5 lượt đối chứng (frame trước lỗi cho calib_step, yaw_flip, implied_speed; frame sau lỗi cho moving_only; 1 lượt kiểm ngẫu nhiên `sequence_02` sạch). Theo sequence: 01 = 3, 02 = 1, 03 = 6, 04 = 2; không track nào quá 2 lượt. T4 dùng 4 lượt cho `sequence_05` (2 xác nhận + 2 đối chứng); còn dư 14 lượt (chi tiết trong `ket-qua/audit_log.csv`)

## 3. Kết quả sequence kiểm tra (sequence 05)

Tóm tắt cờ phát hiện trong `ket-qua/flags_holdout.csv` sau khi khóa tag `lock-d27` (chạy đúng 1 lần):

- Chạy đúng 1 lần với ngưỡng khóa ở tag `lock-d27`: **3 cờ** trên 2 luật.
  - `calib_step` `cam01` frame 12–19, `0.75 deg`. Xác nhận ĐÚNG: tại f12 xe đỗ T3 lệch 15.8 px và xe chạy T8 lệch 16.5 px cùng chiều; f11 vẫn khớp (3.4 / 6.0 px) → lệch calibration từ f12 (`SNS`).
  - `implied_speed` track 3 (95 m/s) và track 8 (91 m/s), frame 14–15. Xác nhận ĐÚNG 2/2: trên `cam05` (không lệch calib), f14 T3 ở xe đỗ (x≈18.9 m, y≈-6.1 m) và T8 ở xe chạy (x≈14.3 m, y≈1.8 m); từ f15 hai ID đổi xe cho nhau và giữ tới cuối → tráo ID giữa một xe đỗ và một xe chạy (`LBL`/`MDL`).
- Precision trên hold-out: **3/3** (`calib_step` 1/1, `implied_speed` 2/2). Không có cờ `moving_only`: trên cả 3 camera xe đỗ và xe chạy lệch như nhau theo từng frame, không thấy chữ ký đồng bộ.
- Bộ ngưỡng khóa trên seq01–04 bắt được cả lỗi calibration nhỏ hơn (0.75° so với 1.10° ở seq01) và dạng tráo ID mới (xe đỗ ↔ xe chạy, khác dạng xe đỗ ↔ xe đỗ ở seq03) mà không cần chỉnh lại ngưỡng.

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`):

- `sequence_01`: Release `cam05` (0 cờ). Hold `cam03` frame 8–19 (`SNS`, bậc calibration 1.10° ≈ 19 px): hiệu chỉnh cam03, chiếu lại và xác nhận xe đỗ/xe chạy dưới ngưỡng. Rework track 3 frame 10–19 trên `cam01` (`LBL`, `size_cv = 0.1111`, LiDAR fill 80%): sửa chiều dài hộp, chỉ bàn giao khi fill ≥ 85%.
- `sequence_02`: Release cả 3 camera: 0 cờ, kiểm ngẫu nhiên f10 `cam05` hộp khớp 2.0 px.
- `sequence_03`: Release `cam03` (0 cờ). Hold `cam05` frame 0–9 (`SNS`/`PRC`, xe chạy lệch hơn xe đỗ 9.7 px): kiểm tra timestamp cam05 và xác nhận lại đoạn f0–9. Rework track 2 (yaw lật 180°, f6–9) và track 4/6 (tráo ID từ f12, 84 m/s) (`LBL`): sửa yaw và ID rồi chạy lại kiểm tra.
- `sequence_04`: Release `cam03`, `cam05` (0 cờ). Rework track 5 frame 0–19 (`LBL`, hộp 9.50 m trong khi LiDAR chỉ 4.77 m = 50%) và box ma track 90 frame 4–11 (`MDL`, 0 điểm LiDAR suốt 8 frame): sửa kích thước track 5, xóa track 90.
- `sequence_05`: Hold `cam01` frame 12–19 (`SNS`, bậc calibration 0.75°, đã xác nhận 15.8/16.5 px): hiệu chỉnh cam01 trước khi Release. Rework track 3/8 frame 14–15 trên `cam05` (`LBL`, implied speed 95/91 m/s, đã xác nhận tráo ID): sửa ID rồi chạy lại luật. Release `cam03` (không có cờ).

## 5. Sử dụng AI (coach cho phép, ghi rõ theo yêu cầu)

- CVAT local của P3 đang ở bản 2.82 (chưa chiếu cuboid 3D lên ảnh). AI (Claude) dựng hình chiếu cuboid + điểm LiDAR lên ảnh camera bằng `scripts/day27_geometry.py` (calibration theo từng frame trong `calib_log.json`), xem 16 lượt ảnh (12 ở T3, 4 ở T4) và đề xuất `finding`. Các dòng này ghi `reviewer = P3-AI` trong `ket-qua/audit_log.csv` và tính vào quỹ 30 lượt.
- Cách nhóm kiểm lại: mỗi `finding` đối chiếu với độ lệch px do `fusion_checks_l2.py` tính và với tọa độ/yaw trong `labels.json`; P1 có thể xem lại cùng (seq, frame, cam) trên CVAT local (xem lại ảnh đã mở không tốn lượt).
- AI cũng hỗ trợ soạn nháp báo cáo nhóm, báo cáo P3 và khung slide; số liệu đều lấy từ tệp trong `ket-qua/`.

## 6. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong 4 tệp báo cáo cá nhân:
  - `report/team/2A202603186_NguyenHoaiNam.md` (`P1` — Trưởng guideline)
  - `report/team/2A202603187_DoHoangAnh.md` (`P2` — Người chạy lệnh)
  - `report/team/2A202603158_NguyenQuocThang.md` (`P3` — Trưởng nhật ký kiêm Điều phối)
  - `report/team/2A202603116_NguyenQuangThuc.md` (`P4` — Trưởng QC)
- Phần cộng điểm Xưởng tính năng CVAT (nếu thực hiện): xem `ket-qua/cvat_features.md` và mã trong `ket-qua/tinh-nang/`.
