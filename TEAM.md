# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): ChillCungAi
- Lớp / Level: K5 - L2
- Nhánh thực hiện: B (khởi động từ A ở T1–T2, hoàn thiện mở rộng B ở T3)
- Repo nhóm: `K5-L2-DAY27-ChillCungAi-FusionAudit`
- Sổ tay phân công & lệnh chạy từng thành viên: xem [PHAN_CONG.md](PHAN_CONG.md)

## Thành viên

Điền đầy đủ thành viên (4 người). Dùng cột `Bí danh` (`P1` … `P4`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Nguyễn Hoài Nam | 2A202603186 | 187205486+NamhocFPT@users.noreply.github.com | P1 | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố; máy CVAT `sequence_01`) |
|   2 | Đỗ Hoàng Anh | 2A202603187 | 2A202603187@student.ai20k | P2 | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, điền `checked/correct`, khóa tag `lock-d27`; máy CVAT `sequence_02` & `sequence_05`) |
|   3 | Nguyễn Quốc Thắng | 2A202603158 | 2A202603158@student.ai20k | P3 | Trưởng nhật ký kiêm Điều phối (độc quyền ghi `audit_log.csv` giữ quỹ 30 lượt, canh giờ, `group_report.md`, 5 slide `present.pdf`; máy CVAT `sequence_03`) |
|   4 | Nguyễn Quang Thức | 2A202603116 | 2A202603116@student.ai20k | P4 | Trưởng QC (`check_report.md`, `qc6.csv`, `decision.md`, kiểm mỗi nhận định có một con số; máy CVAT `sequence_04`) |

### Phân máy CVAT local (`http://localhost:8080`)

Một sequence chỉ nằm trên một máy CVAT; ai cần xem ảnh của sequence nào thì sang máy đó và **báo `P3` ghi `ket-qua/audit_log.csv` trước khi mở** để quỹ 30 lượt không bị đếm trùng:

| Sequence | Máy phụ trách | Tên Task CVAT |
| --- | --- | --- |
| `sequence_01` | `P1` — Nguyễn Hoài Nam | `D27-ChillCungAi-seq01` |
| `sequence_02` | `P2` — Đỗ Hoàng Anh | `D27-ChillCungAi-seq02` |
| `sequence_03` | `P3` — Nguyễn Quốc Thắng | `D27-ChillCungAi-seq03` |
| `sequence_04` | `P4` — Nguyễn Quang Thức | `D27-ChillCungAi-seq04` |
| `sequence_05` *(sau tag `lock-d27`)* | `P2` — Đỗ Hoàng Anh | `D27-ChillCungAi-seq05` *(chỉ dựng nếu còn dư lượt cần xác nhận)* |

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: [TODO-T1: P1 điền track_id xe đỗ ở frame 0 sequence_01 và nhận xét LiDAR - Ảnh - Cuboid]
- Xe chạy track: [TODO-T1: P1 điền track_id xe chạy ở frame 0 sequence_01 và nhận xét LiDAR - Ảnh - Cuboid]
- Nhân chứng đang bất đồng (nếu có): [TODO-T1: P1 điền nguồn đang bất đồng ở cam01/cam03/cam05 tại frame 0]

## Cá nhân

Mỗi thành viên hoàn thiện báo cáo riêng đã được tạo sẵn khung trong `report/team/`:

```text
report/team/2A202603186_NguyenHoaiNam.md
report/team/2A202603187_DoHoangAnh.md
report/team/2A202603158_NguyenQuocThang.md
report/team/2A202603116_NguyenQuangThuc.md
```
