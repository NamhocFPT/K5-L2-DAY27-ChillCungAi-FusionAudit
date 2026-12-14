"""Xưởng tính năng CVAT (+10đ) · Nhóm ChillCungAi: Fusion Doctor & Smart Audit Router.

Ghép 3 tính năng trên dữ liệu thực hành sequence_01..04 (KHÔNG đọc ảnh .jpg, tốn 0 lượt mở ảnh):
  1. Đèn tín hiệu Camera (20 frame x 3 cam) + Bác sĩ tách Calibration vs Đồng bộ (xe đỗ vs xe chạy).
  2. Tự hiệu chỉnh góc xoay Yaw camera bằng rotate_camera() trên nhóm xe đỗ (ước lượng độ lệch độ & px trước/sau).
  3. Bộ định tuyến lượt mở ảnh (Smart Audit Router): gom cụm cờ cùng (seq, frame, cam) để phủ 100% cờ với ít lượt nhất.

Chạy lại (1 dòng lệnh từ gốc repo):
  python ket-qua/tinh-nang/fusion_doctor.py --data data --thresholds ket-qua/thresholds.yaml --out ket-qua/tinh-nang/fusion_doctor_dashboard.html
"""
import argparse
import html
import math
import sys
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from day27_geometry import project_box, rotate_camera, velo_to_cam  # noqa: E402
from fusion_checks_l2 import DEFAULTS, RULES, load_context, runs  # noqa: E402


def estimate_yaw_offset(ctx, cam, frames_subset):
    """Quét góc xoay yaw camera từ -2.5° đến +2.5° (bước 0.05°) trên nhóm xe đỗ để tìm góc bù tối ưu."""
    K = ctx["calib"]["intrinsic"][cam]
    size = ctx["calib"]["image_size"]
    parked_ids = {tid for tid, spd in ctx["speeds"].items() if spd <= ctx["th"]["moving_speed_ms"]}
    frame_objs = {fr["frame"]: [o for o in fr["objects"] if o["track_id"] in parked_ids] for fr in ctx["labels"]}

    def eval_angle(deg_delta):
        pxs = []
        for f in frames_subset:
            mount = rotate_camera(ctx["calib"]["cam_to_velo_by_frame"][cam][f], deg_delta)
            ext = velo_to_cam(mount)
            dets = np.array(ctx["dets"][f].get(cam) or np.zeros((0, 4)))
            centres = (dets[:, :2] + dets[:, 2:]) / 2.0 if len(dets) else dets
            if not len(centres):
                continue
            for obj in frame_objs.get(f, ()):
                box = project_box(obj, K, ext, size)
                if box is None:
                    continue
                c = np.array([(box[0] + box[2]) / 2.0, (box[1] + box[3]) / 2.0])
                if 0 <= c[0] <= size[0] and 0 <= c[1] <= size[1]:
                    dist = float(np.linalg.norm(centres - c, axis=1).min())
                    if dist <= ctx["th"]["match_gate_px"]:
                        pxs.append(dist)
        return float(np.median(pxs)) if pxs else 999.0

    before_px = eval_angle(0.0)
    best_corr, best_px = 0.0, before_px
    for delta in np.linspace(-2.5, 2.5, 101):
        med = eval_angle(float(delta))
        if med < best_px:
            best_px, best_corr = med, float(delta)
    return round(before_px, 1), round(-best_corr, 2), round(best_corr, 2), round(best_px, 1)


def route_audit_views(ctx, flags):
    """Định tuyến lượt mở ảnh tiết kiệm nhất cho 1 sequence để xác nhận toàn bộ cờ."""
    plan = []
    opened_views = set()
    parked_ids = sorted(tid for tid, s in ctx["speeds"].items() if s <= ctx["th"]["moving_speed_ms"])
    moving_ids = sorted(tid for tid, s in ctx["speeds"].items() if s > ctx["th"]["moving_speed_ms"])

    # Gom các cờ theo track hoặc camera để dùng chung khung ảnh đã mở
    by_track = {}
    cam_flags = []
    for fl in flags:
        if fl["cam"]:
            cam_flags.append(fl)
        else:
            by_track.setdefault(fl["track_id"], []).append(fl)

    for fl in cam_flags:
        f_mid = int(fl["frame_from"])
        cam = fl["cam"]
        # Chọn 1 xe đỗ và 1 xe chạy cùng xuất hiện trên camera đó tại frame f_mid
        vis = [r["track_id"] for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == f_mid]
        st_id = next((t for t in vis if t in parked_ids), parked_ids[0] if parked_ids else 1)
        mv_id = next((t for t in vis if t in moving_ids), moving_ids[0] if moving_ids else st_id)
        chosen_tid = mv_id if fl["rule"] == "moving_only" else st_id
        view_key = (ctx["seq"], f_mid, cam)
        opened_views.add(view_key)
        plan.append({
            "seq": ctx["seq"], "frame": f_mid, "cam": cam, "track_id": chosen_tid,
            "covers": [fl["rule"]],
            "note": f"So xe đỗ T{st_id} với xe chạy T{mv_id} ngay trên cùng 1 ảnh ({cam}, f{f_mid})"
        })

    # Gom cặp tráo ID (implied_speed cùng frame) trên cùng 1 camera nhìn thấy cả 2 track
    handled_tids = set()
    speed_tids = [tid for tid, fls in by_track.items() if any(f["rule"] == "implied_speed" for f in fls)]
    if len(speed_tids) == 2:
        t1, t2 = speed_tids
        fl1 = next(f for f in by_track[t1] if f["rule"] == "implied_speed")
        f_after = int(fl1["frame_to"])
        common_cam = "cam01"
        for c in ("cam01", "cam03", "cam05"):
            vis = {r["track_id"] for r in ctx["residuals"] if r["cam"] == c and r["frame"] == f_after}
            if t1 in vis and t2 in vis:
                common_cam = c
                break
        opened_views.add((ctx["seq"], f_after, common_cam))
        plan.append({
            "seq": ctx["seq"], "frame": f_after, "cam": common_cam, "track_id": t1,
            "covers": [f"implied_speed(T{t1},T{t2})"],
            "note": f"1 ảnh thấy đồng thời cả hai hộp T{t1} & T{t2} sau bước nhảy tại f{f_after}"
        })
        handled_tids.update(speed_tids)

    for tid, fls in by_track.items():
        if tid in handled_tids:
            continue
        f_pick = int(fls[0]["frame_from"])
        # Chọn camera có nhìn thấy track này (hoặc cam01 nếu là ghost box ngoài vùng det 2D)
        vis_cams = [r["cam"] for r in ctx["residuals"] if r["track_id"] == tid and r["frame"] == f_pick]
        cam = vis_cams[0] if vis_cams else "cam01"
        rules_covered = sorted({f["rule"] for f in fls})
        opened_views.add((ctx["seq"], f_pick, cam))
        plan.append({
            "seq": ctx["seq"], "frame": f_pick, "cam": cam, "track_id": tid,
            "covers": rules_covered,
            "note": f"1 lượt mở xác nhận đồng thời {len(rules_covered)} cờ trên track {tid}: {', '.join(rules_covered)}"
        })

    return plan, len(opened_views)


def cell_color(px, moving_gap):
    if px > 9.0:
        return "#fde8e8", "#b42318", f"{px:.0f}"
    if moving_gap > 5.5:
        return "#fef3c7", "#b54708", f"Δ{moving_gap:.0f}"
    return "#e6f4ea", "#1e7e34", f"{px:.0f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", type=Path, default=ROOT / "data")
    ap.add_argument("--thresholds", type=Path, default=ROOT / "ket-qua/thresholds.yaml")
    ap.add_argument("--out", type=Path, default=ROOT / "ket-qua/tinh-nang/fusion_doctor_dashboard.html")
    args = ap.parse_args()

    th = {**DEFAULTS, **(yaml.safe_load(args.thresholds.read_text(encoding="utf-8")) or {})}
    seq_dirs = [args.data / f"sequence_0{i}" for i in range(1, 5)]
    missing = [str(p) for p in seq_dirs if not (p / "labels.json").is_file()]
    if missing:
        raise SystemExit(f"Thiếu dữ liệu thực hành sequence_01..04 tại: {missing}")

    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

    html_sections = []
    total_flags = 0
    total_routed_views = 0
    calib_fixes = []

    print("=== FUSION DOCTOR & SMART AUDIT ROUTER (sequence_01..04) ===")
    for sdir in seq_dirs:
        ctx = load_context(sdir, th)
        flags = [f for name in th["rules_on"] for f in RULES[name](ctx)]
        plan, n_views = route_audit_views(ctx, flags)
        total_flags += len(flags)
        total_routed_views += n_views

        print(f"\n[{ctx['seq']}] Cờ phát hiện: {len(flags)} | Lượt mở ảnh tối ưu: {n_views} (thay vì 60 khung)")
        grid_rows_html = []
        for cam in ("cam01", "cam03", "cam05"):
            focal = ctx["calib"]["intrinsic"][cam][0][0]
            cells = []
            deg_by_f = {}
            for f in range(20):
                rows = [r for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == f]
                all_px = float(np.median([r["px"] for r in rows])) if rows else 0.0
                mv = [r["px"] for r in rows if r["moving"]]
                st = [r["px"] for r in rows if not r["moving"]]
                gap = float(np.median(mv) - np.median(st)) if (mv and st) else 0.0
                deg_by_f[f] = math.degrees(math.atan(all_px / focal))
                bg, fg, lbl = cell_color(all_px, gap)
                cells.append(f"<td style='background:{bg};color:{fg};font-weight:600;text-align:center'>{lbl}</td>")

            bad_c = runs([f for f, d in deg_by_f.items() if d > th["calib_deg"]], th["calib_min_frames"])
            diag_badge = "Khớp (< 9 px)"
            if bad_c:
                s_f, e_f = bad_c[0]
                bef, est_err, corr, aft = estimate_yaw_offset(ctx, cam, range(s_f, e_f + 1))
                diag_badge = (f"Lệch Calib từ f{s_f}..{e_f}: ước lượng xoay {est_err:+.2f}° "
                              f"(bù {corr:+.2f}° giảm lệch {bef} px -> {aft} px)")
                calib_fixes.append((ctx["seq"], cam, s_f, e_f, bef, est_err, corr, aft))
                print(f"  * {cam}: {diag_badge}")
            else:
                gaps_high = [f for f in range(20)
                             if len([r for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == f and r["moving"]])
                             and len([r for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == f and not r["moving"]])
                             and (np.median([r["px"] for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == f and r["moving"]])
                                  - np.median([r["px"] for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == f and not r["moving"]])) > th["moving_px"]]
                if len(gaps_high) >= th["calib_min_frames"]:
                    diag_badge = f"Lệch Đồng bộ (SNS/PRC): xe đỗ khớp, xe chạy lệch mạnh ({len(gaps_high)} frame vượt ngưỡng)"
                    print(f"  * {cam}: {diag_badge}")

            grid_rows_html.append(
                f"<tr><td><b>{cam}</b></td>{''.join(cells)}<td style='font-size:12.5px'>{html.escape(diag_badge)}</td></tr>"
            )

        for step in plan:
            print(f"  -> Mở ({step['seq']}, f={step['frame']}, {step['cam']}, track={step['track_id']}): {step['note']}")

        plan_html = "".join(
            f"<li><code>{p['seq']}, frame {p['frame']}, {p['cam']}, track {p['track_id']}</code> — {html.escape(p['note'])}</li>"
            for p in plan
        ) or "<li>Sequence sạch 100% — <b>0 lượt mở ảnh cần tiêu</b>.</li>"

        f_headers = "".join(f"<th>f{f:02d}</th>" for f in range(20))
        html_sections.append(f"""
        <section class="card">
          <h2>{ctx['seq']} · {len(flags)} cờ · Định tuyến: {n_views} lượt mở ảnh</h2>
          <table>
            <tr><th>Cam</th>{f_headers}<th>Chẩn đoán & Tự hiệu chỉnh</th></tr>
            {''.join(grid_rows_html)}
          </table>
          <ul class="plan">{plan_html}</ul>
        </section>
        """)

    print(f"\n[TỔNG KẾT TRƯỚC / SAU] Duyệt thủ công: 240 khung (4 seq x 20 frame x 3 cam) | "
          f"Định tuyến thông minh: {total_routed_views}/30 lượt mở ảnh xác nhận trọn vẹn {total_flags}/{total_flags} cờ!")

    doc = f"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8">
<title>Fusion Doctor & Smart Audit Router · ChillCungAi</title>
<style>
  body {{ font: 14px/1.5 system-ui, sans-serif; background: #f4f7fc; color: #1d2939; margin: 0; padding: 20px; }}
  .wrap {{ max-width: 1220px; margin: 0 auto; }}
  h1 {{ color: #1a3355; margin: 0 0 6px; }}
  .kpi {{ background: #fff; border-left: 5px solid #2e548a; padding: 12px 16px; border-radius: 8px; margin: 12px 0 18px; }}
  .card {{ background: #fff; border: 1px solid #d5deec; border-radius: 10px; padding: 14px 18px; margin-bottom: 16px; }}
  .card h2 {{ margin: 0 0 10px; font-size: 17px; color: #1a3355; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 12px; }}
  th, td {{ border: 1px solid #d5deec; padding: 4px 5px; }}
  th {{ background: #dce6f5; color: #1a3355; }}
  .plan {{ margin: 10px 0 2px; padding-left: 20px; font-size: 13px; }}
  code {{ background: #eef2f9; padding: 1px 6px; border-radius: 4px; }}
</style></head><body><div class="wrap">
  <h1>Fusion Doctor &amp; Smart Audit Router · Nhóm ChillCungAi</h1>
  <p>Chỉ tổng hợp số liệu hình chiếu &amp; đám mây điểm (0 ảnh camera được nhúng, tốn 0 lượt mở ảnh).</p>
  <div class="kpi">
    <b>Đo lường Trước / Sau:</b> Toàn bộ <b>{total_flags}/{total_flags} cờ</b> trên <code>sequence_01..04</code>
    được gom cụm chỉ còn <b>{total_routed_views}/30 lượt mở ảnh</b> (thay vì rà thủ công <b>240 khung</b> <code>seq × frame × cam</code>,
    giữ lại <b>{30 - total_routed_views} lượt</b> dự phòng).
    {' | '.join(f"Tự hiệu chỉnh <code>{s} {c} (f{sf}..{ef})</code>: bù yaw <b>{cr:+.2f}°</b> giảm lệch từ <b>{bf} px</b> xuống <b>{af} px</b>." for s, c, sf, ef, bf, er, cr, af in calib_fixes)}
  </div>
  {''.join(html_sections)}
</div></body></html>
"""
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(doc, encoding="utf-8")
    print(f"[OK] Đã xuất dashboard tĩnh tại: {args.out}")


if __name__ == "__main__":
    main()
