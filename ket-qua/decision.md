# Quyết định bàn giao · Day 27 (Nhóm ChillCungAi)

> Phụ trách chính: **P4 (Nguyễn Quang Thức)**.
> Nguyên tắc Rubric: Quyết định ở **đơn vị nhỏ nhất có bằng chứng** (ví dụ `cam03 từ frame 8–19` hoặc `track 05 frame 10–14`, tránh Hold cả sequence nếu phần còn lại sạch). Mọi dòng `Hold` / `Rework` bắt buộc có **1 con số bằng chứng** và **điều kiện mở lại** rõ ràng.

| Sequence | Đơn vị (camera / track / đoạn frame) | Quyết định | Mã gốc | Con số làm bằng chứng | Điều kiện bàn giao / mở lại |
| --- | --- | --- | --- | --- | --- |
| `sequence_01` | `cam01`, track 3, frame 10–19 | Rework | LBL | `size_cv=0.1111`, LiDAR fill `80%` | Sửa label track 3 rồi chạy lại kiểm tra; chỉ bàn giao khi hộp khớp thân xe và fill đạt `>=85%` |
| `sequence_01` | `cam03`, frame 8–19 | Hold | SNS | Calibration step `1.10°` (`~19 px`) | Hiệu chỉnh cam03, chạy lại projection và xác nhận xe đỗ/xe chạy cùng lệch dưới ngưỡng |
| `sequence_01` | `cam05` | Release | — | Không có cờ | Bàn giao phần camera sạch |
| `sequence_02` | `cam01`, `cam03`, `cam05` | Release | — | `0` cờ trên sequence sạch | Không có điều kiện mở lại |
| `sequence_03` | `cam01`, track 2/4/6, frame 6–12 | Rework | LBL | Yaw flip `180°`; implied speed `84 m/s` | Sửa yaw và ID track, chạy lại kiểm tra; vận tốc suy ra phải về mức xe hợp lý |
| `sequence_03` | `cam03` | Release | — | Không có cờ | Bàn giao phần camera sạch |
| `sequence_03` | `cam05`, frame 0–9 | Hold | SNS | Moving-static `9.7 px` | Kiểm tra đồng bộ cam05, xác nhận lại đoạn frame 0–9 trước khi Release |
| `sequence_04` | `cam01`, track 5, frame 0–19 | Rework | LBL | Box `9.50 m`, LiDAR span `4.77 m` (`50%`) | Sửa label track 5; bàn giao khi kích thước hộp khớp thân xe |
| `sequence_04` | `cam01`, track 90, frame 4–11 | Rework | MDL | `0` điểm LiDAR hỗ trợ trong `8` frame (`<10 pts`) | Xóa/sửa box ma track 90, chạy lại `no_support` và xác nhận không còn box trên mặt đường trống |
| `sequence_04` | `cam03`, `cam05` | Release | — | Không có cờ | Bàn giao phần camera sạch |
| `sequence_05` | `cam01`, frame 12–19 | Hold | SNS | Calibration step `0.75°`, đã xác nhận đúng | Hiệu chỉnh cam01, chạy lại projection rồi mới Release |
| `sequence_05` | `cam05`, track 3/8, frame 14–15 | Rework | LBL | Implied speed `95` và `91 m/s`, đã xác nhận do tráo ID | Sửa ID track 3/8, chạy lại luật; tốc độ suy ra phải về mức xe hợp lý |
| `sequence_05` | `cam03` | Release | — | Không có cờ trên cam03 | Bàn giao phần camera sạch; các lỗi hold-out nằm ở cam01/cam05 |

- Mã nguyên nhân hợp lệ:
  - `LBL`: Người gán nhãn (kích thước sai/trôi, yaw lật, đổi ID, box ma chấp nhận cả `MDL`).
  - `MDL`: Mô hình tiền gán nhãn (box ma không có điểm LiDAR, chấp nhận cả `LBL`).
  - `SNS`: Cảm biến / Calibration xoay (lệch đồng bộ chấp nhận cả `SNS` hoặc `PRC`).
  - `PRC`: Quy trình / Xử lý dữ liệu (lệch đồng bộ, nối track qua khoảng mất dữ liệu, thiếu file calib).
