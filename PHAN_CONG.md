# Sổ Tay Phân Công & Phối Hợp Nhóm ChillCungAi · Lab Day 27

- **Repo nhóm (Public Fork):** `K5-L2-DAY27-ChillCungAi-FusionAudit`
- **Level / Nhánh mục tiêu:** `K5 - L2` · **Nhánh B** *(khởi động chắc Nhánh A ở T1–T2, mở rộng Nhánh B ở T3 để đạt mốc 95–100 điểm)*
- **Hai mốc khóa cứng:** **Phút 80** (tag `lock-d27`) và **Phút 135** (`--checkpoint submit`).

---

## 1. Bảng Chia Việc, Phân Máy CVAT & Quyền Sở Hữu Tệp (Chống Xung Đột Git)

Để 4 người cùng làm song song mà **không bao giờ bị Merge Conflict**, mỗi tệp trong repo chỉ có **đúng 1 người chịu trách nhiệm commit**:

| Bí danh | Thành viên | MSSV | Vai trò | Máy CVAT phụ trách | Tệp ĐỘC QUYỀN chỉnh sửa & commit |
| :---: | :--- | :---: | :--- | :---: | :--- |
| **P1** | **Nguyễn Hoài Nam** *(Chủ repo fork)* | `2A202603186` | **Trưởng guideline** | `sequence_01` (`D27-ChillCungAi-seq01`) | `TEAM.md`, `ket-qua/thresholds.yaml`, `scripts/fusion_checks_l2.py` *(nếu thêm 2 luật nhánh B)*, `report/team/2A202603186_NguyenHoaiNam.md` |
| **P2** | **Đỗ Hoàng Anh** | `2A202603187` | **Người chạy lệnh** | `sequence_02` (+ `sequence_05` ở T4) | `ket-qua/track_health_01..04.csv`, `ket-qua/flags_01..04.csv`, tag `lock-d27`, `ket-qua/flags_holdout.csv`, `report/team/2A202603187_DoHoangAnh.md` |
| **P3** | **Nguyễn Quốc Thắng** | `2A202603158` | **Trưởng nhật ký kiêm Điều phối** | `sequence_03` (`D27-ChillCungAi-seq03`) | `ket-qua/audit_log.csv` **(DUY NHẤT P3 GHI)**, `report/team/group_report.md`, `ket-qua/present.pdf`, `report/team/2A202603158_NguyenQuocThang.md` |
| **P4** | **Nguyễn Quang Thức** | `2A202603116` | **Trưởng QC** | `sequence_04` (`D27-ChillCungAi-seq04`) | `ket-qua/check_report.md`, `ket-qua/qc6.csv`, `ket-qua/decision.md`, `report/team/2A202603116_NguyenQuangThuc.md` |

### Quy tắc Git cho cả 4 máy
1. Trước khi sửa hoặc push: luôn chạy `git pull --rebase`.
2. **Không dùng `git add .` bừa bãi** — ai làm xong tệp nào thì chỉ `git add` đúng tệp của mình (ví dụ P3 chỉ chạy `git add ket-qua/audit_log.csv report/team/2A202603158_NguyenQuocThang.md`).
3. **Tuyệt đối không commit** dữ liệu trong `data/`, file `.zip`, `.pcd`, `.jpg`, `.png`, ảnh chụp màn hình CVAT hay mật khẩu CVAT.

---

## 2. Việc Cần Làm Ngay Khi Vừa Pull Repo Về (4 Máy Làm Song Song)

### Bước A — Cài đặt & Giải nén dữ liệu (Cả 4 thành viên)
1. Clone hoặc pull repo mới nhất:
   ```powershell
   git pull --rebase
   python -m pip install -r requirements.txt
   ```
2. Khi Coach phát `day27_practice.zip`, giải nén vào thư mục `data/` ngay trong gốc repo (sao cho có `data/sequence_01` đến `data/sequence_04`), rồi kiểm tra môi trường + CVAT local (`>= v2.84.0`):
   ```powershell
   python check_setup.py --data data --cvat-url http://localhost:8080
   ```

### Bước B — Mỗi người dựng đúng 1 Task CVAT trên máy mình (Ghi zip ra ngoài repo `../d27-cvat/`)

- **Máy `P1` (Hoài Nam — `sequence_01`):**
  ```powershell
  python scripts/build_cvat_task.py --seq data/sequence_01 --out ../d27-cvat/seq01.zip
  python scripts/push_cvat_labels.py create --seq data/sequence_01 --zip ../d27-cvat/seq01.zip --group ChillCungAi --host http://localhost:8080 --user <tai-khoan-cvat>
  ```
- **Máy `P2` (Hoàng Anh — `sequence_02`):**
  ```powershell
  python scripts/build_cvat_task.py --seq data/sequence_02 --out ../d27-cvat/seq02.zip
  python scripts/push_cvat_labels.py create --seq data/sequence_02 --zip ../d27-cvat/seq02.zip --group ChillCungAi --host http://localhost:8080 --user <tai-khoan-cvat>
  ```
- **Máy `P3` (Quốc Thắng — `sequence_03`):**
  ```powershell
  python scripts/build_cvat_task.py --seq data/sequence_03 --out ../d27-cvat/seq03.zip
  python scripts/push_cvat_labels.py create --seq data/sequence_03 --zip ../d27-cvat/seq03.zip --group ChillCungAi --host http://localhost:8080 --user <tai-khoan-cvat>
  ```
- **Máy `P4` (Quang Thức — `sequence_04`):**
  ```powershell
  python scripts/build_cvat_task.py --seq data/sequence_04 --out ../d27-cvat/seq04.zip
  python scripts/push_cvat_labels.py create --seq data/sequence_04 --zip ../d27-cvat/seq04.zip --group ChillCungAi --host http://localhost:8080 --user <tai-khoan-cvat>
  ```

---

## 3. Kịch Bản Tác Chiến Theo 6 Chặng (180 Phút)

### T1 · Ba Nhân Chứng (00–15′)
- **P3** mở `docs/lab/timer-lab-27.html` trên trình duyệt để bấm giờ cho cả nhóm.
- **P1** mở job `D27-ChillCungAi-seq01` tại **frame 0** (lượt khởi động này **không trừ vào quỹ 30 lượt**), bật 3 ảnh `cam01`, `cam03`, `cam05`, chọn 1 xe đỗ + 1 xe chạy và điền vào mục `## Ghi nhận T1` trong `TEAM.md` (xóa sạch chữ `[TODO-T1...]`, cập nhật lại email thật của 4 bạn nếu cần).
- **P2** pull về và kiểm tra mốc 1:
  ```powershell
  python -m labkit --checkpoint team
  ```

### T2 · Bảng Sức Khỏe Track & Chốt Ngưỡng (15–40′)
- **P2** chạy lệnh xuất 4 bảng sức khỏe track rồi push lên repo:
  ```powershell
  foreach ($s in "01","02","03","04") { python -m labkit --health "sequence_$s" }
  ```
- **P1 + P4** mở `ket-qua/track_health_01..04.csv`, gộp phân bố cả 4 sequence, sắp xếp giảm dần các cột `speed_ms`, `l_mean`, `size_cv`, `max_yaw_jump_deg`, `median_residual_px` để tìm **điểm gãy (chỗ tách nhóm đông bình thường và đuôi dị biệt)**.
- **P1** điền giá trị và `# lý do: <số liệu phân bố cụ thể>` trên **cùng một dòng** cho cả 6 khóa bắt buộc trong `ket-qua/thresholds.yaml` (`calib_min_frames`, `moving_px`, `size_cv`, `yaw_jump_deg`, `v_max_car_ms`, `no_support_frames`; giữ cố định `calib_deg: 0.5`).
- **P2** kiểm mốc 2:
  ```powershell
  python -m labkit --checkpoint thresholds
  ```

### T3 · Chạy Bộ Kiểm Tra & Xác Nhận Cờ Trong Quỹ 30 Lượt (40–80′)
- *(Nếu làm Nhánh B)* **P1** thêm 2 luật mới vào `scripts/fusion_checks_l2.py` từ `rule_template()` (ví dụ: `floating_box` kiểm đáy `z - h/2` lơ lửng khỏi mặt đất và `high_accel` / `box_overlap`) và thêm tên luật vào `rules_on` trong `ket-qua/thresholds.yaml`.
- **P2** chạy bộ kiểm tra cho 4 sequence:
  ```powershell
  foreach ($s in "01","02","03","04") {
    python scripts/fusion_checks_l2.py --seq "data/sequence_$s" --thresholds ket-qua/thresholds.yaml --out "ket-qua/flags_$s.csv"
  }
  ```
- **Quy trình mở ảnh CVAT (BẮT BUỘC QUA P3):**
  1. Chọn mẫu sao cho **mỗi luật được xem `>= 3` cờ** (hoặc tất cả nếu luật đó có `< 3` cờ; lưu ý kiểm cả cờ `size_drift` lẫn `yaw_flip`).
  2. Chỉ tiêu khoảng **22–25 lượt** ở T3 để **dành 5–8 lượt dự phòng cho `sequence_05` ở T4**!
  3. Trước khi P1/P2/P3/P4 mở một `(seq, frame, cam)` mới trên máy giữ sequence đó, đọc cho **P3** ghi ngay 1 dòng vào `ket-qua/audit_log.csv` (kiểm tra `<= 3 lượt/track`, `<= 10 lượt/seq`, **không bao giờ để trống `track_id`, `reason`, `finding`**).
  4. Ngay sau khi xem xong cờ, báo **P2** điền `checked=yes` và `correct=yes` hoặc `no` vào dòng tương ứng trong `ket-qua/flags_0N.csv`.
  5. Nếu phát hiện một sequence sạch mà bị báo nhiều cờ giả: **P1** chỉnh lại ngưỡng, **P2** chạy lại `flags_01..04.csv`, và **P4** ghi rõ lý do chỉnh ngưỡng vào `ket-qua/check_report.md`.
- **P4 + P1** hoàn thiện `ket-qua/check_report.md`: bảng đúng/sai từng luật (precision viết dạng phân số `đúng/đã xem`, ví dụ `3/4`) + bảng độ lệch trung vị (px) so sánh **xe đỗ** và **xe chạy** theo từng camera.
- **Đúng Phút 75–80 — P2 Khóa Ngưỡng Bằng Tag `lock-d27`:**
  ```powershell
  git pull --rebase
  python -m labkit --checkpoint flags
  git status --short
  git add TEAM.md ket-qua
  git commit -m "khoa nguong day 27"
  git tag lock-d27
  git push origin HEAD
  git push origin lock-d27
  ```

### T4 · Chạy Hold-out `sequence_05` Đúng 1 Lần (80–95′)
- Khi Coach phát `day27_holdout_seq05.zip`, **P2** giải nén vào `data/sequence_05` và chạy **đúng 1 lần duy nhất** (tuyệt đối không sửa `thresholds.yaml` nữa):
  ```powershell
  python scripts/fusion_checks_l2.py --seq data/sequence_05 --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_holdout.csv
  python -m labkit --checkpoint holdout
  ```
- Nếu còn dư lượt trong quỹ 30 lượt, **P2** dựng task CVAT `D27-ChillCungAi-seq05` và cùng **P3** dùng nốt số lượt dư để xác nhận các cờ quan trọng của `sequence_05` (ghi tiếp vào `audit_log.csv` và cột `checked/correct` của `flags_holdout.csv`).

### T5 · Phiếu QC 6, Quyết Định, 5 Slide & Báo Cáo Cá Nhân (95–135′)
- **P4** hoàn thiện 15 dòng `sequence_01..05 × cam01,cam03,cam05` trong `ket-qua/qc6.csv` và bảng quyết định theo **đơn vị nhỏ nhất** trong `ket-qua/decision.md` (mã gốc: `LBL` / `MDL` / `SNS` / `PRC`).
- **P3** hoàn thiện `report/team/group_report.md` và xuất 5 slide ra `ket-qua/present.pdf` (**không dán ảnh dữ liệu hay ảnh chụp CVAT vào slide**):
  1. Slide 1 *(P1 cung cấp)*: 6 ngưỡng đã chọn & lý do từ phân bố.
  2. Slide 2 *(P4 cung cấp)*: 1 cờ đúng + 1 cờ sai tiêu biểu kèm bảng precision `đúng/đã xem`.
  3. Slide 3 *(P1 cung cấp)*: Tách Calibration vs Đồng bộ bằng bảng số px xe đỗ / xe chạy.
  4. Slide 4 *(P2 cung cấp)*: Kết quả chạy 1 lần trên `sequence_05` sau `lock-d27`.
  5. Slide 5 *(P4 cung cấp)*: Quyết định Release / Hold / Rework theo đơn vị nhỏ nhất & điều kiện.
- **Cả 4 thành viên (P1, P2, P3, P4)** điền đầy đủ tệp `report/team/<MSSV>_<HoTen>.md` của riêng mình (bao gồm tự trả lời 3 câu Exit ticket, xóa hết mọi nhãn `[TODO...]`).
- **Trước Phút 135 — P2 Kiểm Mốc Cuối & Push:**
  ```powershell
  git pull --rebase
  python -m labkit --checkpoint submit
  git status --short
  git push origin HEAD
  ```

### T6 · Trình Bày, Chất Vấn & Nộp LMS Cá Nhân (135–180′)
- Trình bày **6 phút** + chất vấn **3 phút** (cần minh họa hình ảnh thì mở trực tiếp CVAT local trên máy tương ứng). Câu nào chưa kiểm tra tới thì trả lời trung thực `"chưa kiểm"` kèm điều kiện `Hold` đã ghi trong `qc6.csv`.
- **Bắt buộc cả 4 thành viên** tự đăng nhập tài khoản LMS cá nhân và nộp link fork công khai:
  `https://github.com/NamhocFPT/K5-L2-DAY27-ChillCungAi-FusionAudit`

---

## 4. Sáu Lỗi Khiến `labkit` Báo Đỏ Cần Nhớ Kỹ

1. **Cột `track_id` trong `audit_log.csv` bị trống:** Dù cờ `calib_step` và `moving_only` không có `track_id` trong `flags_0N.csv`, khi ghi vào `audit_log.csv`, **P3 bắt buộc phải điền `track_id`** của chiếc xe đỗ hoặc xe chạy đang dùng để soi trên ảnh đó.
2. **Sót ký tự `...` hoặc `[TODO]`:** Không để dòng nào kết thúc bằng `: ...`, ô bảng `| ... |`, hay tiêu đề `HoVaTen-MSSV`.
3. **Thiếu `# lý do:` trên cùng dòng trong `thresholds.yaml`:** Phải viết đúng chính tả tiếng Việt có dấu `# lý do: <nội dung>` và không được đổi `calib_deg: 0.5`.
4. **Vượt trần ngân sách mở ảnh:** Tổng `<= 30` dòng, mỗi `(seq, track_id)` `<= 3` dòng, mỗi `seq` `<= 10` dòng.
5. **Sai chính tả trong `qc6.csv`:** `verdict` chỉ nhận `Release` / `Hold` / `Rework` (viết hoa chữ đầu); `sync_signature` chỉ nhận `co` / `khong` / `chua_kiem`; mọi dòng `Hold` hoặc `Rework` bắt buộc có `condition`, và nếu `sync_signature != chua_kiem` thì bắt buộc có `main_root_cause` thuộc `LBL` / `MDL` / `SNS` / `PRC`.
6. **Lọt file cấm vào Git:** Trước mọi lần commit, gõ `git status --short` để chắc chắn không có `.pcd`, `.bin`, `.jpg`, `.png`, `.zip`, `.xml` nào bị stage.

---

## 5. Nội Dung Slide 1, Slide 3 & Danh Sách Cờ `sequence_01` (P1 Đã Hoàn Thành Sẵn Cho P2/P3/P4)

### 5.1. Dữ liệu cho Slide 1 (`P3` đưa vào `ket-qua/present.pdf`) — Ngưỡng Đã Khóa & Lý Do Từ Phân Bố
- **Tiêu chí lô giữ cố định:** `calib_deg = 0.5°` (`≈ 9 px` tại tâm ảnh với `fx = fy = 1000 px`).
- **6 ngưỡng bắt buộc + 2 ngưỡng Nhánh B (rút từ `track_health_01..04.csv`, `N = 41` track, `12` luồng camera):**
  - `calib_min_frames = 3`: Loại nhiễu mép ảnh `<= 2` frame, bắt trọn bậc thang `12` frame trên `seq01 cam03` (`f8–19`, `1.10°`).
  - `moving_px = 5.5 px`: `220/220` frame trên `11/12` camera không lỗi đồng bộ có `moving - static <= 4.48 px`; tách hẳn `seq03 cam05` (`9.7 px`, cực đại `13.79 px` ở `f0–9`).
  - `size_cv = 0.05`: `40/41` track có `size_cv <= 0.021` (loại nhiễu `0.021` của cặp tráo ID `seq03 T4/T6`), bắt đúng `1/41` track trôi kích thước `seq01 T3` (`size_cv = 0.1111`, `+25%`).
  - `yaw_jump_deg = 120°`: `40/41` track `= 0.0°`, tách `1/41` track lật hướng `seq03 T2` (`180.0°` ở `f6–9`).
  - `v_max_car_ms = 50 m/s`: `39/41` track `<= 14.1 m/s`, tách `2/41` track tráo ID `seq03 T4 & T6` (`84.4–84.5 m/s` ở `f11–12`).
  - `no_support_frames = 3`: `40/41` track luôn có `336–735 pts/frame`, tách `1/41` box ma `seq04 T90` (`0 pts` suốt `8` frame `f4–11`).
  - **2 luật Nhánh B (`0` cờ giả trên sequence sạch `sequence_02`):** `floating_box` (`floating_m = 0.35 m`, 41/41 track lệch đáy `<= 0.102 m`) & `lidar_underfill` (`min_fill_ratio = 0.85`, 38/38 track sạch đạt `0.983–1.000`, bắt `seq01 T3 = 0.800` và `seq04 T5 = 0.502`).

### 5.2. Dữ liệu cho Slide 3 (`P3` đưa vào `ket-qua/present.pdf`) — Tách Calibration (`SNS`) vs Đồng Bộ (`SNS/PRC`)
- **Nguyên lý:** So độ lệch trung vị (px) giữa **Xe đỗ (`<= 1.0 m/s`)** và **Xe chạy (`> 1.0 m/s`)** trên cùng camera, cùng đoạn frame:
  - **`sequence_01 · cam03` (Frame `8–19` vs Frame `0–7`):**
    - Frame `0–7`: Xe đỗ `1.6 px` | Xe chạy `3.1 px` → **Khớp**.
    - Frame `8–19`: Xe đỗ nhảy lên **`18.7 px`** (`track 4`) | Xe chạy nhảy lên **`20.5 px`** (`track 10`) → **Cả hai nhóm lệch ngang nhau (~19–21 px ≈ 1.10°) dạng bậc thang giữ nguyên** ⇒ **Lệch Calibration (`SNS`) từ frame 8**.
  - **`sequence_03 · cam05` (Frame `0–9` / `0–15`):**
    - Xe đỗ giữ khớp **`2.0 px`** (`track 3`), trong khi Xe chạy lệch mạnh **`14.9 px`** trung vị (riêng xe chạy gần `track 10` lệch **`79.8 px`**, `moving - static = 9.7 px`) ⇒ **Lệch Đồng bộ thời gian (`SNS` / `PRC`) trên `cam05`**.
  - **`sequence_02` (Cả 3 camera):** Xe đỗ `1.6–2.1 px` | Xe chạy `2.3–3.1 px` ⇒ **Chuẩn đối chứng sạch (`0` cờ)**.

### 5.3. Ba Cờ Cần Mở Xác Nhận Trên Máy `P1` (`sequence_01`) — Nhắc `P3` Ghi `audit_log.csv`
Trên `sequence_01` có tổng cộng **3 cờ** (chỉ tốn **2–3 lượt mở ảnh** để xác nhận hết 100% cờ của `sequence_01`):
1. `sequence_01,8,4,cam03,P1,"xác nhận cờ calib_step cam03 f8-19 trên xe đỗ","khung cuboid xe đỗ track 4 và cả bãi xe lệch ~19 px trên cam03 từ f8 trong khi LiDAR vẫn khít -> đúng lỗi calib SNS"`
2. `sequence_01,8,10,cam03,P1,"đối chiếu xe chạy cùng frame 8 cam03 để tách calib vs đồng bộ","cùng ảnh f8 cam03 đã mở: xe chạy track 10 cũng lệch ~20.5 px cùng hướng với xe đỗ -> khẳng định calib SNS"` *(Mẹo: cùng tổ hợp `(sequence_01, frame 8, cam03)` đã mở ở lượt 1 nên tiết kiệm tối đa mắt người!)*
3. `sequence_01,12,3,cam01,P1,"xác nhận cờ size_drift và lidar_underfill track 3 f10-19","hộp 3D track 3 dài 5.44m phình dư ~1.1m khoảng trống so với cụm điểm LiDAR thân xe 4.35m (fill 80%) -> đúng lỗi nhãn LBL"`

