# Quyết định bàn giao · Day 27 (Nhóm ChillCungAi)

> Phụ trách chính: **P4 (Nguyễn Quang Thức)**.
> Nguyên tắc Rubric: Quyết định ở **đơn vị nhỏ nhất có bằng chứng** (ví dụ `cam03 từ frame 8–19` hoặc `track 05 frame 10–14`, tránh Hold cả sequence nếu phần còn lại sạch). Mọi dòng `Hold` / `Rework` bắt buộc có **1 con số bằng chứng** và **điều kiện mở lại** rõ ràng.

| Sequence | Đơn vị (camera / track / đoạn frame) | Quyết định | Mã gốc | Con số làm bằng chứng | Điều kiện bàn giao / mở lại |
| --- | --- | --- | --- | --- | --- |
| `sequence_01` | [TODO-T5: ghi đơn vị nhỏ nhất] | Release / Hold / Rework | [LBL/MDL/SNS/PRC] | [TODO-T5: ghi số px / m/s / pts] | [TODO-T5: ghi điều kiện nếu Hold/Rework] |
| `sequence_02` | [TODO-T5: ghi đơn vị nhỏ nhất] | Release / Hold / Rework | [LBL/MDL/SNS/PRC] | [TODO-T5: ghi số px / m/s / pts] | [TODO-T5: ghi điều kiện nếu Hold/Rework] |
| `sequence_03` | [TODO-T5: ghi đơn vị nhỏ nhất] | Release / Hold / Rework | [LBL/MDL/SNS/PRC] | [TODO-T5: ghi số px / m/s / pts] | [TODO-T5: ghi điều kiện nếu Hold/Rework] |
| `sequence_04` | [TODO-T5: ghi đơn vị nhỏ nhất] | Release / Hold / Rework | [LBL/MDL/SNS/PRC] | [TODO-T5: ghi số px / m/s / pts] | [TODO-T5: ghi điều kiện nếu Hold/Rework] |
| `sequence_05` | [TODO-T5: ghi đơn vị nhỏ nhất] | Release / Hold / Rework | [LBL/MDL/SNS/PRC] | [TODO-T5: ghi số px / m/s / pts] | [TODO-T5: ghi điều kiện nếu Hold/Rework] |

- Mã nguyên nhân hợp lệ:
  - `LBL`: Người gán nhãn (kích thước sai/trôi, yaw lật, đổi ID, box ma chấp nhận cả `MDL`).
  - `MDL`: Mô hình tiền gán nhãn (box ma không có điểm LiDAR, chấp nhận cả `LBL`).
  - `SNS`: Cảm biến / Calibration xoay (lệch đồng bộ chấp nhận cả `SNS` hoặc `PRC`).
  - `PRC`: Quy trình / Xử lý dữ liệu (lệch đồng bộ, nối track qua khoảng mất dữ liệu, thiếu file calib).
