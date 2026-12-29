#!/usr/bin/env python3
"""Objective ffprobe + numpy acoustic audit and JPEG contact-sheet generator for video clips."""
import argparse
import glob
import json
import math
import os
import subprocess


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path):
    v = run([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate,duration",
        "-of", "csv=p=0", path,
    ]).stdout.strip()
    a = run([
        "ffprobe", "-v", "error", "-select_streams", "a:0",
        "-show_entries", "stream=codec_name,sample_rate,channels",
        "-of", "csv=p=0", path,
    ]).stdout.strip()
    dur = float(v.split(",")[-1]) if v else 0.0
    sr = int(a.split(",")[1]) if a and len(a.split(",")) >= 2 else 0
    return {"video": v, "audio": a, "duration": dur, "sample_rate": sr, "size_mb": round(os.path.getsize(path) / 1048576, 2)}


def acoustic_audit(path):
    import numpy as np

    sr = 16000
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
        capture_output=True,
    ).stdout
    if not raw:
        return {"error": "no audio"}
    y = np.frombuffer(raw, dtype=np.float32)
    win = int(0.04 * sr)
    hop = int(0.02 * sr)
    rms_list, f0_list = [], []
    for i in range(0, max(1, len(y) - win), hop):
        fr = y[i:i + win]
        rms = float(np.sqrt(np.mean(fr * fr) + 1e-12))
        rms_list.append(rms)
        if rms > 0.015:
            fr0 = fr - np.mean(fr)
            ac = np.correlate(fr0, fr0, mode="full")[len(fr0) - 1:]
            lo, hi = sr // 320, sr // 70
            if hi < len(ac) and ac[0] > 1e-8:
                peak_idx = int(np.argmax(ac[lo:hi]) + lo)
                if ac[peak_idx] / ac[0] > 0.45:
                    f0_list.append(sr / peak_idx)
    rms_arr = np.array(rms_list)
    db_arr = 20.0 * np.log10(np.maximum(rms_arr, 1e-10))
    pause_floor_db = float(np.percentile(db_arr, 15))
    tail_frames = max(1, int(0.20 / 0.02))
    tail_db = float(np.mean(db_arr[-tail_frames:]))
    f0_med = float(np.median(f0_list)) if f0_list else 0.0
    f0_iqr = (
        float(np.percentile(f0_list, 75) - np.percentile(f0_list, 25)) if f0_list else 0.0
    )
    return {
        "f0_med_hz": round(f0_med, 1),
        "f0_iqr_hz": round(f0_iqr, 1),
        "pause_floor_db": round(pause_floor_db, 1),
        "tail_200ms_db": round(tail_db, 1),
    }


def make_sheet(path, out_jpg, dur, fps=1):
    n = max(1, int(math.ceil(dur * fps)))
    cols = min(5, max(1, n))
    rows = int(math.ceil(n / cols))
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", path,
        "-vf", f"fps={fps},scale=426:240,tile={cols}x{rows}",
        "-q:v", "4", out_jpg,
    ], check=False)


def main():
    p = argparse.ArgumentParser(description="Audit video/audio specs and generate QA contact sheets.")
    p.add_argument("--videos-dir", required=True, help="Directory with MP4 clips")
    p.add_argument("--out-dir", default="./qa_sheets", help="Output folder for contact sheets and report")
    p.add_argument("--fps", type=float, default=1.0, help="Contact-sheet sampling fps (default: 1.0)")
    p.add_argument("--pattern", default="*.mp4", help="Glob pattern (default: *.mp4)")
    p.add_argument("--no-sheets", action="store_true", help="Skip JPEG contact-sheet generation")
    args = p.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    files = sorted(glob.glob(os.path.join(args.videos_dir, args.pattern)))
    if not files:
        raise SystemExit(f"No files matched {os.path.join(args.videos_dir, args.pattern)}")

    report = {}
    print(f"{'Clip':<10} {'MB':>5} {'Dur':>6} {'SR':>6} {'F0med':>7} {'Floor':>7} {'Tail':>7}  Flags")
    print("-" * 72)
    for f in files:
        stem = os.path.splitext(os.path.basename(f))[0]
        pr = probe(f)
        au = acoustic_audit(f)
        flags = []
        if pr["sample_rate"] and pr["sample_rate"] < 48000:
            flags.append(f"LOW_SR({pr['sample_rate']})")
        if pr["size_mb"] < 5.0 and pr["duration"] >= 8.0:
            flags.append("SMALL_FILE")
        if au.get("pause_floor_db", -100) > -38.0:
            flags.append("NOISY_FLOOR/BGM")
        if au.get("tail_200ms_db", -100) > -32.0:
            flags.append("HOT_TAIL")
        report[stem] = {**pr, **au, "flags": flags}
        print(
            f"{stem:<10} {pr['size_mb']:5.1f} {pr['duration']:6.2f} {pr['sample_rate']:6d} "
            f"{au.get('f0_med_hz', 0):7.1f} {au.get('pause_floor_db', 0):7.1f} {au.get('tail_200ms_db', 0):7.1f}  "
            f"{', '.join(flags) or 'OK'}"
        )
        if not args.no_sheets:
            make_sheet(f, os.path.join(args.out_dir, f"qa_{stem}.jpg"), pr["duration"], fps=args.fps)

    out_json = os.path.join(args.out_dir, "audit_report.json")
    with open(out_json, "w", encoding="utf-8") as fp:
        json.dump(report, fp, indent=2)
    print(f"Saved report -> {out_json}")


if __name__ == "__main__":
    main()
