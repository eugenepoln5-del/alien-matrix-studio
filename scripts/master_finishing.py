#!/usr/bin/env python3
"""
Alien Matrix Studio v3.5 — Master Finishing & Quality Audit Script

Combines:
1. Batch/single letterbox black-bar detection (3-frame grayscale luma scan).
2. Unintentional dark/black outage detection (flags >=1.8s dark stretches outside the final 2.5s ending card).
3. EBU R128 loudness & true-peak audit (flags Integrated LUFS outside [-15.5, -13.0] or TP > -1.0 dBTP).
4. Optional smooth pre-climax silence vacuum (25ms linear fade ramp down/up to -60 dB — zero click/pop!).
5. Two-pass linear -14 LUFS / -1.5 dBTP audio mastering (lossless -c:v copy when --grade none).
6. Optional neutral-cinema video pass (crop letterbox to 16:9, lanczos scale, subtle grain, explicit BT.709 tags).

Note: Never prepends a static poster intro (preserves YouTube 0-3s hook retention).
Python 3.9+ stdlib only.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
from typing import Dict, List, Optional, Tuple


VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".m4v"}


def ffprobe_info(video: pathlib.Path) -> Dict:
    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate,color_space",
        "-of", "json",
        str(video),
    ]
    out = subprocess.check_output(cmd, text=True)
    data = json.loads(out)
    streams = data.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    if v_stream is None:
        raise RuntimeError(f"No video stream found in {video}")
    has_audio = any(s.get("codec_type") == "audio" for s in streams)
    dur = float((data.get("format") or {}).get("duration") or 0.0)
    return {
        "width": int(v_stream["width"]),
        "height": int(v_stream["height"]),
        "fps": v_stream.get("r_frame_rate", ""),
        "color_space": v_stream.get("color_space", ""),
        "duration": dur,
        "has_audio": has_audio,
    }


def detect_letterbox_pixels(
    video: pathlib.Path,
    width: int,
    height: int,
    duration: float,
    luma_threshold: int = 14,
) -> Tuple[int, int]:
    """Sample 3 frames and count continuous dark rows on top/bottom; return (top_px, bottom_px)."""
    if duration <= 0.1 or width <= 0 or height <= 0:
        return 0, 0
    sample_ts = [max(0.2, min(duration - 0.1, duration * r)) for r in (0.25, 0.50, 0.75)]
    top_counts: List[int] = []
    bot_counts: List[int] = []

    for ts in sample_ts:
        cmd = [
            "ffmpeg", "-v", "error",
            "-ss", f"{ts:.3f}",
            "-i", str(video),
            "-frames:v", "1",
            "-vf", "format=gray",
            "-f", "rawvideo",
            "-",
        ]
        raw = subprocess.check_output(cmd)
        if len(raw) < width * height:
            continue

        top_px = 0
        for y in range(height // 2):
            row = raw[y * width : (y + 1) * width]
            if sum(row) / width <= luma_threshold:
                top_px += 1
            else:
                break

        bot_px = 0
        for y in range(height - 1, height // 2, -1):
            row = raw[y * width : (y + 1) * width]
            if sum(row) / width <= luma_threshold:
                bot_px += 1
            else:
                break

        top_counts.append(top_px)
        bot_counts.append(bot_px)

    if not top_counts:
        return 0, 0
    return min(top_counts), min(bot_counts)


def detect_dark_outages(
    video: pathlib.Path,
    duration: float,
    min_dur: float = 1.8,
    pix_th: float = 0.10,
    pic_th: float = 0.90,
    tail_guard_sec: float = 2.5,
) -> List[Dict]:
    """Detect unintentional dark/black stretches (>=min_dur) outside the final tail_guard_sec."""
    cmd = [
        "ffmpeg", "-hide_banner", "-v", "info",
        "-i", str(video),
        "-vf", f"blackdetect=d={min_dur:.2f}:pix_th={pix_th:.2f}:pic_th={pic_th:.2f}",
        "-an", "-f", "null", "-",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    outages: List[Dict] = []
    pattern = re.compile(
        r"black_start:([\d.]+)\s+black_end:([\d.]+)\s+black_duration:([\d.]+)"
    )
    tail_cutoff = max(0.0, duration - tail_guard_sec)
    for m in pattern.finditer(res.stderr):
        b_start = float(m.group(1))
        b_end = float(m.group(2))
        b_dur = float(m.group(3))
        if b_start >= tail_cutoff:
            continue
        outages.append({
            "start": round(b_start, 3),
            "end": round(b_end, 3),
            "duration": round(b_dur, 3),
        })
    return outages


def parse_loudnorm_json(stderr_text: str) -> Dict:
    matches = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", stderr_text, re.S)
    if not matches:
        raise RuntimeError("Could not parse loudnorm JSON measurements from FFmpeg stderr.")
    return json.loads(matches[-1])


def measure_loudness(
    video: pathlib.Path,
    extra_af: str = "",
    target_i: float = -14.0,
    target_tp: float = -1.5,
    target_lra: float = 11.0,
) -> Dict:
    af_parts = []
    if extra_af:
        af_parts.append(extra_af)
    af_parts.append(
        f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:print_format=json"
    )
    cmd = [
        "ffmpeg", "-hide_banner", "-v", "info",
        "-i", str(video),
        "-vn", "-af", ",".join(af_parts),
        "-f", "null", "-",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return parse_loudnorm_json(res.stderr)


def build_vacuum_expr(
    vacuum_start: float,
    vacuum_dur: float,
    ramp_sec: float = 0.025,
    floor_gain: float = 0.001,
) -> str:
    """
    Build a smooth linear-ramp volume expression (no 0ms step clicks/pops!).
    Drops smoothly from 1.0 to floor_gain (-60 dB default) over ramp_sec,
    holds flat, then ramps cleanly back to 1.0 over ramp_sec.
    """
    s = vacuum_start
    e = vacuum_start + vacuum_dur
    r = max(0.005, min(ramp_sec, vacuum_dur * 0.45))
    f = floor_gain
    delta = 1.0 - f
    expr = (
        f"if(lt(t\\,{s:.4f})\\,1\\,"
        f"if(lt(t\\,{s + r:.4f})\\,1-{delta:.6f}*(t-{s:.4f})/{r:.4f}\\,"
        f"if(lte(t\\,{e - r:.4f})\\,{f:.6f}\\,"
        f"if(lte(t\\,{e:.4f})\\,{f:.6f}+{delta:.6f}*(t-{e - r:.4f})/{r:.4f}\\,1))))"
    )
    return f"volume=eval=frame:volume='{expr}'"


def build_base_af(
    vacuum_start: float,
    vacuum_dur: float,
    vacuum_ramp: float,
) -> str:
    filters: List[str] = []
    if vacuum_dur > 0.0:
        filters.append(build_vacuum_expr(vacuum_start, vacuum_dur, ramp_sec=vacuum_ramp))
    filters.append("highpass=f=22")
    return ",".join(filters)


def build_video_filter(
    width: int,
    height: int,
    top_px: int,
    bot_px: int,
    target_w: int,
    target_h: int,
    grade: str,
) -> str:
    filters: List[str] = []
    if top_px >= 6 or bot_px >= 6:
        safe_top = top_px + 2 if top_px >= 6 else 0
        safe_bot = bot_px + 2 if bot_px >= 6 else 0
        eff_h = max(64, height - safe_top - safe_bot)
        eff_w = min(width, int(round(eff_h * 16 / 9)))
        eff_w -= eff_w % 2
        eff_h -= eff_h % 2
        x0 = (width - eff_w) // 2
        filters.append(f"crop={eff_w}:{eff_h}:{x0}:{safe_top}")
    filters.append(f"scale={target_w}:{target_h}:flags=lanczos")
    filters.append("setsar=1")
    if grade == "neutral-cinema":
        filters.append("eq=contrast=1.04:saturation=1.02,noise=alls=3:allf=t+u")
    filters.append("format=yuv420p")
    return ",".join(filters)


def audit_file(
    video: pathlib.Path,
    luma_threshold: int,
    min_black_dur: float,
    tail_guard_sec: float,
    target_i: float,
    target_tp: float,
    target_lra: float,
) -> Dict:
    info = ffprobe_info(video)
    top_px, bot_px = detect_letterbox_pixels(
        video, info["width"], info["height"], info["duration"], luma_threshold
    )
    has_bars = top_px >= 6 or bot_px >= 6
    dark_outages = detect_dark_outages(
        video, info["duration"], min_dur=min_black_dur, tail_guard_sec=tail_guard_sec
    )

    loud_data: Optional[Dict] = None
    loud_flags: List[str] = []
    if info["has_audio"]:
        loud_data = measure_loudness(
            video, target_i=target_i, target_tp=target_tp, target_lra=target_lra
        )
        in_i = float(loud_data["input_i"])
        in_tp = float(loud_data["input_tp"])
        if in_i < -15.5 or in_i > -13.0:
            loud_flags.append(f"LUFS_OUT_OF_RANGE ({in_i:.2f}, target -15.5..-13.0)")
        if in_tp > -1.0:
            loud_flags.append(f"TRUE_PEAK_HOT ({in_tp:.2f} dBTP, limit <= -1.0)")
    else:
        loud_flags.append("NO_AUDIO_STREAM")

    passed = (not has_bars) and (not dark_outages) and (not loud_flags)
    return {
        "file": str(video),
        "width": info["width"],
        "height": info["height"],
        "fps": info["fps"],
        "duration": round(info["duration"], 3),
        "color_space": info["color_space"],
        "top_black_px": top_px,
        "bottom_black_px": bot_px,
        "has_letterbox": has_bars,
        "dark_outages": dark_outages,
        "input_i_lufs": float(loud_data["input_i"]) if loud_data else None,
        "input_tp_dbtp": float(loud_data["input_tp"]) if loud_data else None,
        "input_lra_lu": float(loud_data["input_lra"]) if loud_data else None,
        "loudness_flags": loud_flags,
        "status": "PASS" if passed else "FLAGGED",
    }


def master_video(
    inp: pathlib.Path,
    out: pathlib.Path,
    grade: str,
    target_w: int,
    target_h: int,
    crf: int,
    luma_threshold: int,
    vacuum_start: float,
    vacuum_dur: float,
    vacuum_ramp: float,
    target_i: float,
    target_tp: float,
    target_lra: float,
) -> Dict:
    info = ffprobe_info(inp)
    if not info["has_audio"]:
        raise RuntimeError(f"Input has no audio stream to master: {inp}")

    top_px, bot_px = detect_letterbox_pixels(
        inp, info["width"], info["height"], info["duration"], luma_threshold
    )
    base_af = build_base_af(vacuum_start, vacuum_dur, vacuum_ramp)

    print("Pass 1/2: Measuring loudness...")
    m = measure_loudness(
        inp, extra_af=base_af, target_i=target_i, target_tp=target_tp, target_lra=target_lra
    )
    print(
        f"  Measured input: I={m['input_i']} LUFS | TP={m['input_tp']} dBTP | LRA={m['input_lra']} LU"
    )

    pass2_af = (
        f"{base_af},"
        f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:"
        f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
        f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
        f"offset={m['target_offset']}:linear=true:print_format=summary"
    )

    cmd = ["ffmpeg", "-y", "-hide_banner", "-v", "info", "-i", str(inp)]
    if grade == "none":
        print("Pass 2/2: Mastering audio (-14 LUFS linear) with lossless video copy (-c:v copy)...")
        cmd += ["-c:v", "copy"]
    else:
        print(
            f"Pass 2/2: Mastering audio + {grade} video ({target_w}x{target_h}, BT.709, letterbox crop)..."
        )
        vf = build_video_filter(
            info["width"], info["height"], top_px, bot_px, target_w, target_h, grade
        )
        cmd += [
            "-vf", vf,
            "-c:v", "libx264", "-preset", "slow", "-crf", str(crf),
            "-pix_fmt", "yuv420p",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        ]

    out.parent.mkdir(parents=True, exist_ok=True)
    cmd += [
        "-af", pass2_af,
        "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
        "-movflags", "+faststart",
        str(out),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    summary_lines = [
        line.strip()
        for line in res.stderr.splitlines()
        if any(k in line for k in ("Output Integrated", "Output True Peak", "Output LRA"))
    ]
    for line in summary_lines:
        print(" ", line)
    return {
        "input": str(inp),
        "output": str(out),
        "grade": grade,
        "top_black_px": top_px,
        "bottom_black_px": bot_px,
        "measured_input": m,
        "summary": summary_lines,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Alien Matrix Studio v3.5 — Blackbar/Dark-Outage/Loudness Audit & -14 LUFS Mastering"
    )
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--input", help="Single video file path.")
    src.add_argument("--input-dir", help="Directory of video files for batch --audit-only.")

    parser.add_argument("--audit-only", action="store_true", help="Only audit; do not render output video.")
    parser.add_argument("--output", default="", help="Mastered output video path (single --input mode).")
    parser.add_argument("--report-path", default="", help="Optional JSON report path (avoids writing into input dir).")

    parser.add_argument(
        "--grade",
        choices=["none", "neutral-cinema"],
        default="none",
        help="Video pass mode: 'none' keeps -c:v copy (default); 'neutral-cinema' crops bars + scales + subtle grain + BT.709.",
    )
    parser.add_argument("--target-width", type=int, default=1920, help="Target width for --grade neutral-cinema (default 1920).")
    parser.add_argument("--target-height", type=int, default=1080, help="Target height for --grade neutral-cinema (default 1080).")
    parser.add_argument("--crf", type=int, default=16, help="x264 CRF when re-encoding video (default 16).")

    parser.add_argument("--luma-threshold", type=int, default=14, help="Letterbox black-row luma threshold (default 14).")
    parser.add_argument("--min-black-dur", type=float, default=1.8, help="Flag dark/black outages >= seconds (default 1.8).")
    parser.add_argument("--tail-guard-sec", type=float, default=2.5, help="Ignore ending black card in last N seconds (default 2.5).")

    parser.add_argument("--vacuum-start", type=float, default=0.0, help="Optional pre-climax silence start second.")
    parser.add_argument("--vacuum-dur", type=float, default=0.0, help="Optional pre-climax silence duration (0 = disabled).")
    parser.add_argument("--vacuum-ramp", type=float, default=0.025, help="Smooth linear ramp seconds for silence vacuum (default 0.025s).")

    parser.add_argument("--target-i", type=float, default=-14.0, help="Target Integrated LUFS (default -14.0).")
    parser.add_argument("--target-tp", type=float, default=-1.5, help="Target True Peak dBTP (default -1.5).")
    parser.add_argument("--target-lra", type=float, default=11.0, help="Target LRA LU (default 11.0).")
    args = parser.parse_args()

    if args.input_dir and not args.audit_only:
        print("ERROR: --input-dir is only supported with --audit-only.", file=sys.stderr)
        return 1

    if not args.audit_only and not args.output:
        print("ERROR: --output is required unless --audit-only is set.", file=sys.stderr)
        return 1

    if args.audit_only:
        if args.input:
            targets = [pathlib.Path(args.input).expanduser().resolve()]
        else:
            in_dir = pathlib.Path(args.input_dir).expanduser().resolve()
            if not in_dir.is_dir():
                print(f"ERROR: Directory not found: {in_dir}", file=sys.stderr)
                return 1
            targets = sorted(p for p in in_dir.iterdir() if p.is_file() and p.suffix.lower() in VIDEO_EXTS)

        if not targets:
            print("WARNING: No video files found to audit.")
            return 0

        results = []
        flagged = 0
        for idx, v in enumerate(targets, 1):
            if not v.is_file():
                print(f"ERROR: File not found: {v}", file=sys.stderr)
                return 1
            r = audit_file(
                v,
                luma_threshold=args.luma_threshold,
                min_black_dur=args.min_black_dur,
                tail_guard_sec=args.tail_guard_sec,
                target_i=args.target_i,
                target_tp=args.target_tp,
                target_lra=args.target_lra,
            )
            results.append(r)
            if r["status"] != "PASS":
                flagged += 1
            i_str = f"{r['input_i_lufs']:.2f}" if r["input_i_lufs"] is not None else "N/A"
            tp_str = f"{r['input_tp_dbtp']:.2f}" if r["input_tp_dbtp"] is not None else "N/A"
            print(
                f"[{idx:02d}/{len(targets):02d}] {v.name} | {r['width']}x{r['height']} "
                f"| bars=({r['top_black_px']},{r['bottom_black_px']}) "
                f"| dark_outages={len(r['dark_outages'])} "
                f"| I={i_str} LUFS TP={tp_str} dBTP | {r['status']}"
            )
            if r["dark_outages"]:
                print(f"    dark outages: {r['dark_outages']}")
            if r["loudness_flags"]:
                print(f"    loudness flags: {r['loudness_flags']}")

        if args.report_path:
            rp = pathlib.Path(args.report_path).expanduser().resolve()
            rp.parent.mkdir(parents=True, exist_ok=True)
            rp.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"Report saved: {rp}")

        print(f"Audit complete: {len(results)} file(s), {flagged} flagged.")
        return 0

    inp = pathlib.Path(args.input).expanduser().resolve()
    out = pathlib.Path(args.output).expanduser().resolve()
    if not inp.is_file():
        print(f"ERROR: Input file not found: {inp}", file=sys.stderr)
        return 1

    res = master_video(
        inp=inp,
        out=out,
        grade=args.grade,
        target_w=args.target_width,
        target_h=args.target_height,
        crf=args.crf,
        luma_threshold=args.luma_threshold,
        vacuum_start=args.vacuum_start,
        vacuum_dur=args.vacuum_dur,
        vacuum_ramp=args.vacuum_ramp,
        target_i=args.target_i,
        target_tp=args.target_tp,
        target_lra=args.target_lra,
    )
    if args.report_path:
        rp = pathlib.Path(args.report_path).expanduser().resolve()
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Report saved: {rp}")
    print(f"Mastering complete: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
