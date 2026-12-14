# Xưởng tính năng CVAT · Nhóm ChillCungAi

Hướng dẫn đầy đủ: [ngay-27/nang-cao-cvat.md](../ngay-27/nang-cao-cvat.md).
Chỉ ghi số tổng hợp. Không dán ảnh, ảnh chụp màn hình hay nhãn gốc.

## Nhật ký chỗ đau khi dùng CVAT

| # | Đang làm gì | Tốn bao nhiêu (click / giây / frame phải lướt) | Mong CVAT làm gì | Bản trả phí có chưa? |
| --- | --- | --- | --- | --- |
| 1 | Tìm camera và frame bắt đầu lệch hình chiếu trên 1 sequence 3D | Phải kéo thanh trượt qua `20 frame × 3 camera = 60 khung ảnh` (~90–120 giây/sequence) và dễ nướng mất ngân sách mở ảnh vào đoạn đầu sạch (`frame 0–7` của `seq01 cam03`) | Hiển thị thanh **Đèn tín hiệu độ lệch Camera** dọc timeline và tự tách chẩn đoán Calibration vs Đồng bộ, kèm ước lượng góc xoay bù | không |
| 2 | Chọn thứ tự mở ảnh xác nhận nhiều luật khác nhau trong quỹ 30 lượt | Mỗi lần đối chiếu thủ công giữa các bảng CSV mất `15–20 click`, dễ mở trùng nhiều frame rời rạc cho cùng một track (`seq01 track 3` có cả `size_drift` và `lidar_underfill`; `seq03` có cặp tráo ID `track 4 & 6`) | Có **Bộ định tuyến lượt duyệt (Smart Audit Router)** gom nhiều cờ về cùng 1 khung `(frame, cam)` tối ưu nhất trước khi mở ảnh | không |
| 3 | Kiểm tra hộp cuboid 3D bị kéo giãn quá thân xe thật hoặc rỗng điểm LiDAR | Phải xoay/zoom góc nhìn 3D từng track qua 20 frame (`~30 click/track`) mới nhận ra `seq04 track 5` dài `9.50 m` nhưng cụm điểm xe thật chỉ dài `4.77 m` | Tự động cảnh báo **Luật vật lý 3D** (tỉ lệ điểm LiDAR lấp đầy hộp `pt_span_l / l < 85%`, đáy hộp lệch mặt đường, hộp ma `< 10 pts`) ngay trên sidebar | không |

## Thẻ 1 · Bác sĩ Cảm biến & Tự hiệu chỉnh góc Camera (Cam-Sync Doctor & Auto-Yaw)

| Mục | Nội dung |
| --- | --- |
| Nguồn | Lỗi nhãn/cảm biến thật kết hợp chỗ đau số `1` trong nhật ký |
| Lỗi thật hoặc chỗ đau hôm nay | `sequence_01 · cam03 · frame 8–19` (xe đỗ `track 4` lệch `18.7 px`, xe chạy `track 10` lệch `20.5 px`, vượt ngưỡng `0.5° ≈ 9 px`) và `sequence_03 · cam05 · frame 0–9` (xe đỗ `track 3` khớp `2.0 px`, xe chạy lệch trung vị `14.9 px`, riêng `track 10` lệch `79.8 px`) |
| Họ lỗi | calibration & đồng bộ |
| Người gán nhãn đang khổ ở đâu | Khi thấy hộp chiếu lệch trên ảnh CVAT 3D, người gán nhãn không biết nên sửa cuboid 3D hay báo lỗi cảm biến, và mất hàng chục lần kéo timeline để tìm đúng frame bắt đầu lệch. |
| Hành vi mong muốn trong CVAT | Khi nạp task 3D có sidecar calibration, CVAT hiển thị lưới đèn tín hiệu Xanh/Vàng/Đỏ theo `frame × camera`, tự động so xe đỗ với xe chạy để phân loại `Calibration` hay `Đồng bộ`, và quét góc yaw trên xe đỗ để gợi ý góc hiệu chuẩn bù (độ). |
| CVAT hiện có | Từ bản `v2.84.0`, CVAT đã chiếu tĩnh cuboid 3D lên ảnh ngữ cảnh (`related images`) theo ma trận `cvat-image-meta`. |
| Còn thiếu | Chưa có biểu đồ/lưới nhiệt độ lệch hình chiếu theo thời gian, chưa tách vật tĩnh/vật động và chưa có công cụ ước lượng góc bù ngoại tham số ([cvat#11396](https://github.com/cvat-ai/cvat/issues/11396), [cvat#5227](https://github.com/cvat-ai/cvat/issues/5227)). |
| Tier | ⭐⭐⭐ (ghép ⭐ Đèn tín hiệu + ⭐⭐ Bác sĩ xe đỗ/xe chạy + ⭐⭐⭐ Tự hiệu chỉnh góc) |

## Thẻ 2 · Bộ định tuyến ngân sách mắt người (Smart Audit Router)

| Mục | Nội dung |
| --- | --- |
| Nguồn | Chỗ đau số `2` trong nhật ký khi quản lý quỹ 30 lượt mở ảnh |
| Lỗi thật hoặc chỗ đau hôm nay | Trên `sequence_01..04` có `240` khung `(4 seq × 20 frame × 3 cam)` và `10` cờ thuộc `8` luật; nếu mở riêng lẻ từng cờ sẽ tốn `10–15` lượt, dễ chạm trần `10 lượt/seq` hoặc `3 lượt/track` |
| Họ lỗi | thao tác CVAT / tiết kiệm mắt người cho mọi họ lỗi |
| Người gán nhãn đang khổ ở đâu | Reviewer phải tự dò chéo nhiều dòng cờ CSV để đoán xem mở camera nào, frame nào sẽ nhìn thấy được cả xe đỗ lẫn xe chạy hoặc thấy cả 2 xe bị tráo ID cùng lúc. |
| Hành vi mong muốn trong CVAT | Khi bộ auto-QC xuất danh sách cờ, CVAT gom cụm đa mục tiêu và đề xuất danh sách tối thiểu các lượt mở `(frame, cam, track_id)` sao cho 1 khung hình xác nhận được nhiều cờ đồng thời nhất. |
| CVAT hiện có | Tab Issues chỉ hoạt động trên job 2D; workspace Standard 3D chưa hiện danh sách điểm nóng hay gợi ý gom cụm frame cần duyệt. |
| Còn thiếu | Thiếu hàng đợi duyệt thông minh (Smart QA Queue) cho workspace 3D point cloud ([cvat#6417](https://github.com/cvat-ai/cvat/issues/6417)). |
| Tier | ⭐⭐ |

## Thẻ 3 · Thước kiểm định Vật lý & Độ lấp đầy LiDAR (3D Physics & LiDAR Fill Inspector)

| Mục | Nội dung |
| --- | --- |
| Nguồn | Lỗi nhãn thật kết hợp chỗ đau số `3` trong nhật ký |
| Lỗi thật hoặc chỗ đau hôm nay | `sequence_01 · track 3 · frame 10–19` (hộp phình từ `4.35 m` lên `5.44 m`, độ trải LiDAR chỉ chiếm `80%`), `sequence_04 · track 5 · frame 0–19` (hộp dài `9.50 m` nhưng cụm điểm thân xe thật chỉ `4.77 m` = `50%`), và `sequence_04 · track 90 · frame 4–11` (`0 pts` suốt 8 frame) |
| Họ lỗi | vật lý / size drift / ghost |
| Người gán nhãn đang khổ ở đâu | Nhìn nhanh trên mặt chiếu hoặc bảng thuộc tính khó biết hộp `9.50 m` là xe buýt gán nhầm lớp `Car` hay là xe con `4.77 m` bị kéo thừa gấp đôi khoảng không rỗng. |
| Hành vi mong muốn trong CVAT | Khi vẽ hoặc sửa cuboid 3D, CVAT đo tức thời tỉ lệ lấp đầy cụm điểm LiDAR dọc 3 trục hộp (`pt_span / box_size`), độ lệch đáy hộp `z - h/2` so với mặt đường trung vị và số điểm bên trong để cảnh báo ngay khi hộp rỗng hoặc kéo thừa `> 15%`. |
| CVAT hiện có | Hiển thị điểm LiDAR bên trong hộp 3D ở ba hình chiếu trực giao (top / side / front). |
| Còn thiếu | Chưa có bất kỳ bộ kiểm tra quy luật vật lý 3D tự động nào ở cả bản Community lẫn Enterprise. |
| Tier | ⭐⭐ |

---

## Tính năng đã làm thật: Ghép Thẻ 1 + Thẻ 2 (kèm bộ luật Thẻ 3) thành `Fusion Doctor & Smart Audit Router`

**Chạy lại (1 dòng lệnh duy nhất, từ gốc repo):**

```bash
python ket-qua/tinh-nang/fusion_doctor.py --data data --thresholds ket-qua/thresholds.yaml --out ket-qua/tinh-nang/fusion_doctor_dashboard.html
```

**Đầu ra:** In báo cáo chẩn đoán + góc hiệu chuẩn + lộ trình mở ảnh ra terminal, đồng thời xuất trang Dashboard HTML tĩnh `ket-qua/tinh-nang/fusion_doctor_dashboard.html` (mở trực tiếp bằng trình duyệt; chỉ gồm lưới màu số liệu 20 frame × 3 camera, hoàn toàn không nhúng ảnh camera).

**Số đo trước / sau:**

| Sequence | Trước (duyệt khung / mở rời rạc từng cờ) | Sau (có `Fusion Doctor & Smart Audit Router`) | Ghi chú đo lường cụ thể |
| --- | --- | --- | --- |
| 01 | `60` khung ảnh (`3` cờ rời rạc) | **`2 / 60` khung (`2` lượt mở ảnh)** xác nhận đủ `3/3` cờ; sai số nhóm xe đỗ `cam03` (`f8–19`) giảm từ **`18.7 px` xuống `2.2 px`** | Tự động ước lượng `cam03` xoay lệch **`+0.90°`** từ frame 8; bù `-0.90°` đưa độ lệch về chuẩn `< 0.5°` |
| 02 | `60` khung ảnh phải lướt kiểm tra | **`0 / 60` khung (`0` lượt mở ảnh)** | Lưới đèn tín hiệu Xanh `60/60` ô (`<= 3.1 px`), nhận diện ngay sequence sạch |
| 03 | `60` khung ảnh (`4` cờ rời rạc) | **`3 / 60` khung (`3` lượt mở ảnh)** xác nhận đủ `4/4` cờ | Gom cặp tráo ID `track 4 & track 6` vào chung `1` ảnh tại `frame 12, cam01` |
| 04 | `60` khung ảnh (`3` cờ rời rạc) | **`2 / 60` khung (`2` lượt mở ảnh)** xác nhận đủ `3/3` cờ | Gom `size_plausible` + `lidar_underfill` của `track 5` vào chung `1` lượt mở tại `frame 0` |

- **Tổng hợp toàn đợt thực hành (`sequence_01..04`):** Chỉ cần **`7 / 30` lượt mở ảnh** (thay vì rà trên `240` khung `seq × frame × cam`, hoặc `10` lượt mở rời rạc cho `10` cờ) để xác nhận trọn vẹn **`10 / 10` cờ**, giữ lại **`23 / 30` lượt** an toàn cho nhóm và tập hold-out!

**Giới hạn đã biết:** Phép tự hiệu chỉnh góc (`Auto-Yaw`) hiện quét 1 bậc tự do quanh trục đứng camera (`yaw`) dựa trên nhóm xe đỗ và bỏ qua méo ống kính rìa ảnh; nếu camera bị lệch đồng thời cả `pitch/roll` hoặc trong khung hình không có vật tĩnh nào (`0` xe đỗ) thì cần kết hợp thêm điểm đặc trưng mặt đường.

**Dùng AI?** Có: hỗ trợ viết khung mã hiển thị bảng HTML và kiểm thử hàm hình học trên dữ liệu số; nhóm kiểm chứng lại gợi ý bằng cách đối chiếu trực tiếp đầu ra góc `-0.90°` (`18.7 px -> 2.2 px` trên nhóm xe đỗ) với phép chiếu `day27_geometry.py`, kiểm tra `0` cờ giả trên sequence sạch `sequence_02` và xác nhận trên CVAT local.

**Tốn lượt mở ảnh?** Không (`0` lượt — công cụ chỉ tính toán trên tọa độ số và xuất lưới màu, không mở hay hiển thị bất kỳ tệp ảnh `.jpg` nào).
