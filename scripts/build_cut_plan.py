#!/usr/bin/env python3
"""Align dialogue script lines to Faster-Whisper word timestamps via monotonic DP.

Outputs:
1. A frame-accurate JSON cut plan (ready for ChatCut Desktop / NLE import).
2. A verbatim SRT file split cleanly into <= max_chars cards (fixing ASR homophones).
"""
import argparse
import difflib
import json
import os
import re


SAMPLE_MAPPING = {
    "H": {"1": "M01", "2": "M03", "3": "M03"},
    "A": {"1": "M02", "2": "M02", "3": "M04"},
    "overrides": {
        "H1": {"pad_in": 0.0, "start_zero": True, "pad_out": 0.30},
        "A3": {"pad_out": 0.80, "audioFadeOutFrames": 2}
    },
    "unbroken_clips": {
        "H23": {"src_in": 0.0, "src_out": 8.50}
    }
}


def norm(s):
    s = s.lower()
    s = s.replace("100", "one hundred").replace("55", "fifty five").replace("23", "twenty three")
    s = s.replace("4.5", "four and a half")
    s = re.sub(r"[^a-z0-9']+", " ", s)
    return [t for t in s.split() if t]


def parse_script(script_path, h_map, a_map):
    text = open(script_path, encoding="utf-8").read()
    lines = []
    h_idx = a_idx = 0
    for raw in text.splitlines():
        s = raw.strip()
        if not s or s.startswith("[") or s.startswith("#"):
            continue
        if s.startswith("HUMAN:"):
            h_idx += 1
            key = str(h_idx)
            if key not in h_map:
                raise SystemExit(f"Missing HUMAN line H{h_idx} in mapping['H']")
            lines.append({"id": f"H{h_idx}", "speaker": "HUMAN", "clip": h_map[key], "text": s[6:].strip()})
        elif s.startswith("ALIEN:"):
            a_idx += 1
            key = str(a_idx)
            if key not in a_map:
                raise SystemExit(f"Missing ALIEN line A{a_idx} in mapping['A']")
            lines.append({"id": f"A{a_idx}", "speaker": "ALIEN", "clip": a_map[key], "text": s[6:].strip()})
    if not lines:
        raise SystemExit(f"No HUMAN:/ALIEN: lines found in {script_path}")
    return lines


def flatten_words(clip_data):
    out = []
    for seg in clip_data["segments"]:
        for w in seg.get("words", []):
            txt = w["w"].strip()
            toks = norm(txt)
            if not toks:
                continue
            for i, t in enumerate(toks):
                f0 = i / len(toks)
                f1 = (i + 1) / len(toks)
                out.append({
                    "t": t,
                    "s": w["s"] + (w["e"] - w["s"]) * f0,
                    "e": w["s"] + (w["e"] - w["s"]) * f1,
                })
    return out


def align_clip_lines(clip_id, clip_lines, clip_data):
    words = flatten_words(clip_data)
    if not words:
        raise SystemExit(f"No word timestamps found for clip {clip_id}")
    w_toks = [w["t"] for w in words]
    line_toks = [norm(l["text"]) for l in clip_lines]
    n_lines, n_words = len(clip_lines), len(words)

    if n_lines == 1:
        t_str = " ".join(line_toks[0])
        c_str = " ".join(w_toks)
        ratio = round(difflib.SequenceMatcher(None, t_str, c_str).ratio(), 3)
        return [(words[0]["s"], words[-1]["e"], ratio)]

    NEG = -1e9
    dp = [[(NEG, -1)] * (n_words + 1) for _ in range(n_lines + 1)]
    dp[0][0] = (0.0, -1)

    for i in range(n_lines):
        target = line_toks[i]
        t_len = len(target)
        t_str = " ".join(target)
        for a in range(n_words + 1):
            if dp[i][a][0] <= NEG / 2:
                continue
            lo = max(a + 1, a + max(1, t_len - 3))
            hi = min(n_words, a + t_len + 4)
            if i == n_lines - 1:
                lo = hi = n_words
            for b in range(lo, hi + 1):
                cand = " ".join(w_toks[a:b])
                sim = difflib.SequenceMatcher(None, t_str, cand).ratio()
                sc = dp[i][a][0] + sim * t_len - abs((b - a) - t_len) * 0.04
                if sc > dp[i + 1][b][0]:
                    dp[i + 1][b] = (sc, a)

    bounds = [None] * n_lines
    cur = n_words
    for i in range(n_lines - 1, -1, -1):
        _, prev = dp[i + 1][cur]
        if prev < 0:
            raise SystemExit(f"Alignment failed on {clip_id} line {clip_lines[i]['id']}")
        bounds[i] = (prev, cur)
        cur = prev

    return [
        (
            words[a]["s"],
            words[b - 1]["e"],
            round(difflib.SequenceMatcher(None, " ".join(line_toks[i]), " ".join(w_toks[a:b])).ratio(), 3),
        )
        for i, (a, b) in enumerate(bounds)
    ]


def split_caption_lines(text, max_len=52):
    text = text.strip()
    if len(text) <= max_len:
        return [text]
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", text) if p.strip()]
    chunks, cur = [], ""
    for p in parts:
        if not cur:
            cur = p
        elif len(cur) + 1 + len(p) <= max_len:
            cur += " " + p
        else:
            chunks.append(cur)
            cur = p
    if cur:
        chunks.append(cur)

    final = []
    for ch in chunks:
        if len(ch) <= max_len:
            final.append(ch)
        elif "," in ch:
            c = ""
            for s in (x.strip() for x in re.split(r"(?<=,)\s+", ch) if x.strip()):
                if not c:
                    c = s
                elif len(c) + 1 + len(s) <= max_len:
                    c += " " + s
                else:
                    final.append(c)
                    c = s
            if c:
                final.append(c)
        else:
            ws = ch.split()
            mid = len(ws) // 2
            final.append(" ".join(ws[:mid]))
            final.append(" ".join(ws[mid:]))
    return final


def fmt_srt(sec):
    ms = max(0, int(round(sec * 1000)))
    h = ms // 3600000; ms %= 3600000
    m = ms // 60000; ms %= 60000
    s = ms // 1000; ms %= 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    p = argparse.ArgumentParser(description="Build monotonic DP tight-cut plan + verbatim SRT.")
    p.add_argument("--script", help="Path to Markdown/text script with HUMAN:/ALIEN: lines")
    p.add_argument("--mapping", help="JSON mapping H/A line numbers to master clip stems")
    p.add_argument("--transcripts", help="Path to transcripts JSON from extract_whisper_timestamps.py")
    p.add_argument("--out-plan", default="chatcut_cut_plan.json", help="Output cut plan JSON path")
    p.add_argument("--out-srt", default="episode_en.srt", help="Output verbatim SRT path")
    p.add_argument("--fps", type=int, default=24, help="Timeline frame rate (default: 24)")
    p.add_argument("--pad-in", type=float, default=0.08, help="Leading pad seconds (default: 0.08)")
    p.add_argument("--pad-out", type=float, default=0.15, help="Trailing pad seconds (default: 0.15)")
    p.add_argument("--max-chars", type=int, default=52, help="Max caption card chars (default: 52)")
    p.add_argument("--black-seconds", type=float, default=1.5, help="Trailing #000000 cut-to-black seconds")
    p.add_argument("--sample-mapping", action="store_true", help="Print sample mapping JSON and exit")
    args = p.parse_args()

    if args.sample_mapping:
        print(json.dumps(SAMPLE_MAPPING, indent=2))
        return

    for req in ("script", "mapping", "transcripts"):
        if not getattr(args, req):
            p.error(f"--{req} is required (or pass --sample-mapping)")

    mapping = json.load(open(args.mapping, encoding="utf-8"))
    trans = json.load(open(args.transcripts, encoding="utf-8"))
    lines = parse_script(args.script, mapping["H"], mapping["A"])
    overrides = mapping.get("overrides", {})
    unbroken = mapping.get("unbroken_clips", {})

    by_clip = {}
    for idx, l in enumerate(lines):
        by_clip.setdefault(l["clip"], []).append((idx, l))

    aligned = {}
    for clip_id, items in sorted(by_clip.items()):
        clip_lines = [l for _, l in items]
        clip_data = trans[clip_id]
        dur = float(clip_data["duration"])
        raw_spans = align_clip_lines(clip_id, clip_lines, clip_data)
        n = len(items)
        for i in range(n):
            idx, l = items[i]
            ws, we, ratio = raw_spans[i]
            ov = overrides.get(l["id"], {})
            if l["id"] in unbroken:
                s = float(unbroken[l["id"]].get("src_in", 0.0))
                e = min(dur, float(unbroken[l["id"]].get("src_out", dur)))
            else:
                s = 0.0 if ov.get("start_zero") else max(0.0, ws - float(ov.get("pad_in", args.pad_in)))
                e = min(dur, we + float(ov.get("pad_out", args.pad_out)))
                if "max_end" in ov:
                    e = min(e, float(ov["max_end"]))
                if i > 0:
                    mid = (raw_spans[i - 1][1] + ws) / 2.0
                    s = max(s, mid)
                if i < n - 1:
                    mid = (we + raw_spans[i + 1][0]) / 2.0
                    e = min(e, mid)
            s, e = max(0.0, round(s, 4)), min(dur, round(e, 4))
            assert e > s + 0.15, f"Invalid span for {l['id']} ({clip_id}): {s} -> {e}"
            aligned[idx] = (s, e, ws, we, ratio, ov)

    cuts, srt_cards = [], []
    cur_frame = 0
    max_card_len = 0
    low_matches = []

    for idx, l in enumerate(lines):
        s, e, ws, we, ratio, ov = aligned[idx]
        if ratio < 0.72:
            low_matches.append((l["id"], l["clip"], ratio))
        dur_frames = max(6, int(round((e - s) * args.fps)))
        cut = {
            "lineId": l["id"],
            "speaker": l["speaker"],
            "clip": l["clip"],
            "startFrame": cur_frame,
            "durationFrames": dur_frames,
            "sourceInUs": int(round(s * 1_000_000)),
            "srcIn": round(s, 3),
            "srcOut": round(e, 3),
            "matchRatio": ratio,
            "text": l["text"],
        }
        if "audioFadeOutFrames" in ov:
            cut["audioFadeOutFrames"] = int(ov["audioFadeOutFrames"])
        cuts.append(cut)

        tl_s = cur_frame / args.fps
        tl_e = (cur_frame + dur_frames) / args.fps
        sub_s = max(tl_s, tl_s + (ws - s) - 0.04)
        sub_e = min(tl_e, tl_s + (we - s) + 0.12)
        if sub_e <= sub_s + 0.3:
            sub_s, sub_e = tl_s, tl_e
        chunks = split_caption_lines(l["text"], max_len=args.max_chars)
        total_chars = sum(len(c) for c in chunks)
        t_cur = sub_s
        for ci, c in enumerate(chunks):
            max_card_len = max(max_card_len, len(c))
            frac = len(c) / total_chars if total_chars else 1.0
            t_end = sub_e if ci == len(chunks) - 1 else (t_cur + (sub_e - sub_s) * frac)
            srt_cards.append({"s": round(t_cur, 3), "e": round(t_end, 3), "text": c})
            t_cur = t_end
        cur_frame += dur_frames

    black_frames = int(round(args.black_seconds * args.fps))
    plan = {
        "fps": args.fps,
        "dialogueFrames": cur_frame,
        "dialogueSeconds": round(cur_frame / args.fps, 3),
        "blackEndStartFrame": cur_frame,
        "blackEndFrames": black_frames,
        "totalFrames": cur_frame + black_frames,
        "totalSeconds": round((cur_frame + black_frames) / args.fps, 3),
        "lineCount": len(cuts),
        "captionCardCount": len(srt_cards),
        "maxCardLen": max_card_len,
        "cuts": cuts,
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.out_plan)), exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(args.out_srt)), exist_ok=True)
    with open(args.out_plan, "w", encoding="utf-8") as fp:
        json.dump(plan, fp, ensure_ascii=False, indent=2)
    with open(args.out_srt, "w", encoding="utf-8") as fp:
        for i, c in enumerate(srt_cards, 1):
            fp.write(f"{i}\n{fmt_srt(c['s'])} --> {fmt_srt(c['e'])}\n{c['text']}\n\n")

    print(f"LINES: {len(cuts)} | CARDS: {len(srt_cards)} | MAX LEN: {max_card_len} | TOTAL: {plan['totalSeconds']:.2f}s ({plan['totalFrames']}f)")
    if low_matches:
        print("LOW MATCH WARNINGS:", low_matches)


if __name__ == "__main__":
    main()
