#!/usr/bin/env python3
"""Extract word-level timestamps from master video clips using faster-whisper."""
import argparse
import glob
import json
import os
import time


def parse_args():
    p = argparse.ArgumentParser(description="Extract word-level timestamps from MP4 clips.")
    p.add_argument("--videos-dir", required=True, help="Directory containing master MP4 clips (e.g. M01.mp4)")
    p.add_argument("--out", required=True, help="Output JSON path (e.g. transcripts.json)")
    p.add_argument("--model", default="small.en", help="Whisper model name (default: small.en)")
    p.add_argument("--device", default="cpu", help="Device: cpu, cuda, or mps (default: cpu)")
    p.add_argument("--compute-type", default="int8", help="CTranslate2 compute_type (default: int8)")
    p.add_argument("--language", default="en", help="Language code (default: en)")
    p.add_argument("--pattern", default="*.mp4", help="Glob pattern inside videos-dir (default: *.mp4)")
    p.add_argument("--only", default="", help="Comma-separated clip stems to re-transcribe (merges into --out)")
    return p.parse_args()


def main():
    args = parse_args()
    from faster_whisper import WhisperModel

    t0 = time.time()
    model = WhisperModel(args.model, device=args.device, compute_type=args.compute_type)
    print(f"Loaded {args.model} ({args.device}/{args.compute_type}) in {time.time() - t0:.1f}s")

    only_set = {x.strip() for x in args.only.split(",") if x.strip()}
    data = {}
    if only_set and os.path.exists(args.out):
        with open(args.out, encoding="utf-8") as fp:
            data = json.load(fp)

    files = sorted(glob.glob(os.path.join(args.videos_dir, args.pattern)))
    if not files:
        raise SystemExit(f"No files matched {os.path.join(args.videos_dir, args.pattern)}")

    count = 0
    for f in files:
        stem = os.path.splitext(os.path.basename(f))[0]
        if only_set and stem not in only_set:
            continue
        segs, info = model.transcribe(
            f, word_timestamps=True, language=args.language, vad_filter=False
        )
        seg_list = []
        for s in segs:
            words = [
                {"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)}
                for w in (s.words or [])
                if w.word.strip()
            ]
            seg_list.append({
                "s": round(s.start, 3),
                "e": round(s.end, 3),
                "text": s.text.strip(),
                "words": words,
            })
        last_e = (
            seg_list[-1]["words"][-1]["e"]
            if (seg_list and seg_list[-1]["words"])
            else (seg_list[-1]["e"] if seg_list else 0.0)
        )
        gap = round(info.duration - last_e, 3)
        data[stem] = {
            "duration": round(info.duration, 3),
            "last_word_end": last_e,
            "tail_gap": gap,
            "segments": seg_list,
        }
        flag = " [TIGHT TAIL]" if gap < 0.15 else ""
        preview = " / ".join(x["text"] for x in seg_list)
        print(f"{stem}: dur={info.duration:.2f}s last={last_e:.2f}s gap={gap:.2f}s{flag} | {preview}")
        count += 1

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fp:
        json.dump(dict(sorted(data.items())), fp, ensure_ascii=False, indent=2)

    print(f"DONE: transcribed {count} clip(s), saved {len(data)} total entries to {args.out} in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
