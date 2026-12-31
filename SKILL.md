---
name: alien-matrix-studio
description: End-to-end prestige SOP (v3.5) for sci-fi alien x human dialogue video matrices (YouTube 16:9 + TikTok 3:4/9:16). Covers 4-ledger continuity, NolanX 8-point cinema gate, 40%-50% pure B-Roll + 3-angle empty scene plates + OTS + silent reaction shot pools, anti-snap-back directing, F0 voice-consistency checks, 3-tier glitch triage, native 1080p ChatCut 4-track audio & dual-color highlight subtitles, automated blackbar/dark-outage/LUFS finishing (-14 LUFS / -1.5 dBTP), and CTR-safe cover/vertical distribution packs.
---

# Alien Matrix Studio v3.5

A battle-tested, **7-stage prestige pipeline** for producing high-retention sci-fi dialogue episodes (5-minute YouTube 16:9 documentaries + full 9:16 TikTok cinema vertical packs) — engineered to eliminate the talking-head wallpaper look, camera snap-back, teleporting continuity breaks, `0.00s` audio bleed, voice-actor drift, and under-loud `-19 LUFS` flat exports caught in our 4-episode post-mortem audit.

> **v3.5 Key Changes (replacing v3.0)**
> - **Hard visual variety floor**: `40%–50%` pure spectacle/macro B-Roll + 3-angle empty scene plates + matched-lighting OTS + `2–3s` silent reaction shot pool (no more 60%–82% floating close-ups).
> - **4-Ledger continuity & editorial decoupling**: Scene/Weather/Light, Costume/Glasses/Prop, Standing/Axis, Emotion/Setup-Payoff ledgers; decouple `1.5–4.5s` editorial cuts from `6–10s` generated clips (`0.5–1.0s` handles; NO `0.00s` zero-gap slicing).
> - **Anti-snap-back & 3-mode voice tagging**: Never intercut adjacent clips starting from the exact same static frame; explicitly tag `SPEAKING` / `SILENT REACTION (MOUTH CLOSED)` / `VOICEOVER (NO SPEAKER ON SCREEN)`.
> - **Native 1080p 4-track audio + `-14 LUFS` mastering**: `1920×1080` timeline, Dialogue + continuous Room Tone + SFX + mood-matched segmented BGM + smooth 25ms-ramped pre-climax silence vacuum + `scripts/master_finishing.py` automated blackbar/dark-outage/LUFS audit & linear mastering.
> - **Dual-color keyword-highlight cinema subtitles** synced to exact spoken onset (no spoil-ahead pop-in).

---

## Stage 0 — Matrix Isolation, Universe Bible (`BIBLE.md`) & 3-Rule Routing

1. **One episode per fresh session, one folder per IP/episode.** Never mix two series or cast members in the same conversation context.
2. **Before writing ANY storyboard, keyframe, or video prompt, read BOTH:**
   - Your local `BIBLE.md` (template: [references/bible-template.md](references/bible-template.md)) — locking character English anchors, **180° screen axis** per IP, voice gender locks, approved public URLs, and `_RETIRED_*` asset quarantine.
   - **[references/cinema-directing-bible.md](references/cinema-directing-bible.md)** (**v3.5 mandatory**) — locking ARRI/focal-length optics, shot-size escalation, `<=12%` scale anchor, `4:1`/`8:1+` lighting ratios, 4-ledger continuity, 3-tier glitch triage, and the **8-point cinema gate**.
3. **Image-generation routing rule**: Prefer your host's built-in Nano Banana / `image-generator` first; fall back to ToAPIs `gemini-nano-banana-3` API on 503/rate-limits. **Never** manually stitch/composite banners or key art with PIL/FFmpeg.
4. **Hard Exclusions (Never Adopt)**:
   - NO `1.5s` static poster intro before frame 0 (kills YouTube 0–3s hook retention).
   - NO vertical soap-opera tropes (slap-face cliches break hard sci-fi tone).
   - NO `"keep camera completely locked during dialogue"` rules.

---

## Stage 1 — Script Economy, 4-Ledger Continuity & 3-Hat Audit

1. **Cut `~30%` filler 1-word back-channel lines** (`"Psyche?"`, `"The Sun?"`, `"Life?"`) that force exhausting ping-pong cuts.
2. Drive narrative with **But / Therefore** causality, a **3-beat visual motif**, and an **opening-to-ending mirror**.
3. **0–3s Hook Rule**: Open immediately mid-conflict with **active visual spectacle + counter-intuitive hook line** inside a unified sci-fi world (no pitch-black void, no static talking-head warmup, no static poster card).
4. **Fill the 4-Ledger Continuity Table** (details in [references/cinema-directing-bible.md](references/cinema-directing-bible.md)) before spending any credits:
   - ① Fact & Timeline Ledger
   - ② Scene / Weather / Lighting Ledger (zero 12s teleports between sunlit bridges and overcast towers)
   - ③ Costume / Eyewear / Prop & Standing Ledger (match jacket pockets/zippers, glasses shape, sit/stand posture, 180° axis)
   - ④ Emotion & Setup-Payoff Ledger (zero crying-to-blank-stare resets)
5. Run a **3-Hat Self-Audit**: **Writer** → **Script Supervisor** → **Producer** (`40%–50%` B-Roll budget check).

---

## Stage 2 — Scene Asset Kit & Keyframe QA (Zero Talking-Head Deserts)

Before spending video credits, inspect every approved 16:9 keyframe using a **read-only subagent**:

- **Hard Visual Ratio**: Plan **`40%–50%` pure spectacle / environment / macro B-Roll** covering the opening `0–20s` and finale climax as well as mid-act revelations.
- **Per-Scene Asset Trio**:
  - **3-angle empty environment plates** (front / geometrically flipped reverse / `EWS` scale plate with human height `<=12%` of frame).
  - **Matched-lighting OTS** (over-the-shoulder) and single-speaker close-ups matching the exact same sky, weather, and key/rim light.
  - **Hero Prop Turnaround**: `#2B2D30` neutral-gray 3-view sheet for recurring props (sample tubes, golden records, handheld consoles).
- **Silent Reaction Pool**: Generate `3–4` cheap `2–3s` (`4–5s` raw) silent listening/shock clips (`MOUTH CLOSED`) per episode to cover J/L audio edits and create genuine breathing pauses.
- **Post-Only Anti-Digital HUD**: Never ask video models to animate dense digits/charts; overlay post graphics at `<=5` English words with wide tracking.

---

## Stage 3 — NolanX 8-Point Gate, Anti-Snap-Back & 3-Mode Voice Tagging

Read [references/cinema-directing-bible.md](references/cinema-directing-bible.md) and [references/nolanx-prompt-playbook.md](references/nolanx-prompt-playbook.md) before drafting prompts.

1. **Pass the mandatory 8-Point Cinema Pre-Flight Checklist on EVERY shot** (optical lens + DoF, shot-size escalation & `<=12%` scale anchor, `4:1`/`8:1+` lighting ratio, **1 action + 1 monotonic camera move** passing the 6-slot lint, playable micro-beats, 180° axis + dry audio, 4-ledger continuity, anti-snap-back & 3-mode voice tagging).
2. **Decouple Editorial Shots (`1.5–4.5s`) from Generation Clips (`6–10s`)**:
   - Include **`0.5–1.0s` head/tail trim handles** on every clip.
   - **FORBIDDEN**: Stuffing 4 alternating beat lines into one static-start clip and slicing them with `0.00s` gaps.
   - **FORBIDDEN**: Intercutting two clips that start from the exact same static first frame back-to-back (triggers camera snap-back and background time-reversal like falling meteors resetting). Always interpose a B-Roll cutaway, OTS, or silent reaction shot!
3. **3-Mode Explicit Voice Tagging (append dry-voice / NO-BGM suffix to EVERY clip)**:
   - `SPEAKING ON SCREEN` — exact lip-sync speaker only; listeners silent mouth closed.
   - `SILENT REACTION — MOUTH CLOSED` — zero spoken words, natural breath/blink/reaction only.
   - `VOICEOVER — NO SPEAKER ON SCREEN` — explicit gender lock (e.g., `young woman's voice, NEVER male voice`).
4. **Always pass only `first_frame_image`** (except intentional locked-frame timelapse morphs sharing identical foreground anchors). Fix symmetric-outfit axis flips for `$0` with `ffmpeg -vf hflip`.

---

## Stage 4 — 4-Clip Pilot Gate → Full Concurrent Batch

1. Generate fresh random `client_request_id` values via Node crypto (`toapis-<unix>-<8hex>`). Track every `client_request_id`, `task_id`, public URL, cost, status, and QA verdict in `toapis_tracker.json`.
2. **Pilot Gate first (4 clips, ~$0.40)**: opening spectacle hook, key B-Roll/timelapse morph, matched-lighting OTS or emotional CU centerpiece, and finale hold.
3. Once the pilot passes QA, upload approved keyframes once (reuse URLs across shots & covers), submit batches of 9–10, poll via timers (never shell `sleep`), and download outputs into `videos/M01.mp4..MXX.mp4`. Never resubmit a `running` or `unknown` task.

---

## Stage 5 — Objective Acoustic + Visual QA & 3-Tier Glitch Triage

Run [scripts/audit_audio_and_sheets.py](scripts/audit_audio_and_sheets.py) on every downloaded batch, then delegate visual inspection to parallel read-only subagents:

```bash
python3 scripts/audit_audio_and_sheets.py \
  --videos-dir ./videos \
  --out-dir ./qa_sheets \
  --fps 1
```

Catch defects before editing:
- **Voice-actor drift (`F0` check)**: Flag any character whose median `F0` drifts **`>15 Hz`** across clips (switch to unified TTS voiceover over reaction/B-Roll shots or regenerate).
- **Sample-rate / bitrate anomaly**: Flag clips dropping below `48000 Hz` or unusually small file sizes.
- **3-Tier Glitch Triage & 2-Strike Rule**:
  1. **Tier 1 — Edit around it (`$0`)**: Trim tail glitch, cover with a `2–3s` silent reaction shot or B-Roll cutaway, or apply `hflip` for symmetrical axis flips.
  2. **Tier 2 — Frame patch / inpaint (`low cost`)**: Fix static HUD/edge artifacts on frame 0 locally and patch.
  3. **Tier 3 — Regenerate (last resort)**: **2-Strike Rule** — if a shot fails twice with the same prompt/framing, immediately simplify the camera move or change shot size.

---

## Stage 6 — Native 1080p ChatCut 4-Track Finishing & `-14 LUFS` Master Gate

See [references/chatcut-and-distribution.md](references/chatcut-and-distribution.md) for exact presets and BGM mood pairings.

1. **Extract word-level timestamps & build cut plan + `<=52`-char SRT**:
   ```bash
   python3 scripts/extract_whisper_timestamps.py --videos-dir ./videos --out ./transcripts.json --model small.en
   python3 scripts/build_cut_plan.py \
     --script ./script.md --mapping ./line_to_clip_map.json --transcripts ./transcripts.json \
     --out-plan ./chatcut_cut_plan.json --out-srt ./episode_en.srt \
     --fps 24 --max-chars 52 --black-seconds 1.5
   ```
2. **Assemble in ChatCut Desktop on a NATIVE `1920×1080 @ 24fps` timeline** (NEVER edit at 720p and upscale!):
   - Leave **`0.4–1.2s` natural breathing pauses** using J/L cuts over B-Roll or silent reaction shots.
   - Apply **`2–4` frame audio fade-in/fade-out** on every spoken edit boundary (NO `0.00s` zero-gap hard cuts!).
   - **4-Track Audio**:
     - `A1 Dialogue` (`anchor`)
     - `A2 Continuous Ambience / Room Tone` (eliminates "cliff ↔ vacuum booth" noise drops across B-Roll!)
     - `A3 SFX & Transitions` (impacts, rain, lava, risers, whooshes)
     - `A4 Mood-Matched Segmented BGM` (`follower`, `duckDepthDb: -7`, `36f` chapter crossfades; **never** score dread/extinction with upbeat plucky strings!)
   - **Dual-Color Keyword-Highlight Cinema Subtitles**: White bold `#FFFFFF` + amber-gold `#FFD166` or ice-cyan `#7DD3FC` highlights on key numbers/twist words, strong contrast over bright scenes, **pop IN strictly at spoken onset** (never spoil-ahead).
   - **Clean Ending**: Smooth `1.0–1.5s` audio fade-out before the `36f` (`1.5s`) `#000000` black card.
3. **Run automated master audit & linear `-14 LUFS / -1.5 dBTP` finishing** ([scripts/master_finishing.py](scripts/master_finishing.py)):
   ```bash
   # Read-only audit: letterbox bars + >=1.8s dark outages (outside final 2.5s) + LUFS/TP
   python3 scripts/master_finishing.py --input ./episode_1080p.mp4 --audit-only --report-path ./audit.json

   # Lossless -c:v copy audio mastering to YouTube -14 LUFS / -1.5 dBTP (optional 25ms-ramped vacuum silence)
   python3 scripts/master_finishing.py \
     --input ./episode_1080p.mp4 \
     --output ./episode_1080p_mastered.mp4 \
     --vacuum-start 228.5 --vacuum-dur 1.3
   ```
   *(Pass `--grade neutral-cinema --target-width 1920 --target-height 1080` to also crop hidden letterbox bars, add uniform micro-grain, and write explicit BT.709 color tags.)*

---

## Stage 7 — CTR-Safe Covers & Full 9:16 Cinema Vertical Pack

1. **YouTube 16:9 Covers (2K A/B via `gemini-nano-banana-3`)**: Title in **top-left / top-center**; **keep the entire bottom-right quadrant 100% dark and empty** so YouTube's duration badge never covers text.
2. **TikTok 3-Piece Pack (NO 65s cutdown — ship the full cinema vertical!)**:
   - **3:4 2K vertical cover** (title top-center safe zone; bottom 22% & far-right dark).
   - **Full `1080×1920` 9:16 cinema vertical video** via [scripts/render_tiktok_vertical.sh](scripts/render_tiktok_vertical.sh) (`textfile=` + `expansion=none` apostrophe-safe!).
   - **Copy & engagement kit**: 3 English hook captions + hashtags, **1-second A/B or YES/NO poll pinned comment**, FAQ reply templates, and 6 high-res stills for TikTok Photo Mode.
