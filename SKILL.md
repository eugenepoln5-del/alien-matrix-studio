---
name: alien-matrix-studio
description: End-to-end industrial SOP for sci-fi alien x human dialogue video matrices (YouTube 16:9 + TikTok 3:4/9:16). Covers multi-IP Universe Bible locking, full NolanX Cinema Directing Bible & 6-point cinema gate (ARRI/T1.8 lenses, shot-size escalation, 4:1/8:1 lighting ratio, risk-graded camera choreography, Scheme B on-location immersion, actor micro-performance), single-speaker Muse Video 2 pooling with dry-voice lock, first-last frame timelapse morphs, 4-clip pilot gate, objective F0/F3 acoustic + contact-sheet QA, Faster-Whisper DP tight-cutting into ChatCut Desktop with ducked sci-fi BGM & cinema captions, and CTR-safe cover/vertical distribution packs.
---

# Alien Matrix Studio v3.0

A battle-tested, **6-stage industrial pipeline** for producing high-retention sci-fi dialogue episodes (5-minute YouTube 16:9 documentaries + full 9:16 TikTok cinema vertical packs) for under **$5 per episode** in video generation spend.

> Real benchmark: **41 master clips + 3 surgical retakes (44 generations, 0 API errors)** = **$4.992** total on `muse-video-2` (720p), assembled into **106 tight-cut ping-pong beats (`5:09.5`)** with `-19.6 to -22.5 LUFS` mix, `15.8–19.6 dB` voice-to-BGM clarity, and `100%` single-line cinema captions.

---

## Stage 0 — Matrix Isolation & Universe Bible (`BIBLE.md`)

1. **One episode per fresh session, one folder per IP/episode.** Never mix two series or cast members in the same conversation context.
2. **Before writing ANY storyboard, keyframe, or video prompt, read BOTH:**
   - Your local `BIBLE.md` (template: [references/bible-template.md](references/bible-template.md)) — locking character English anchors, **180° screen axis** per IP (e.g. IP A: Alien Left `→` / Human Right `←`; IP B: Human Left `→` / Alien Right `←`), voice gender locks, approved public URLs, and `_RETIRED_*` asset quarantine.
   - **[references/cinema-directing-bible.md](references/cinema-directing-bible.md)** (**v3.0 mandatory**) — locking ARRI/focal-length optics, shot-size escalation, `4:1`/`8:1+` lighting ratios, risk-graded motivated camera choreography, and playable actor micro-beats so every agent platform (Codex, Antigravity, Claude Code, Cursor) outputs identical prestige cinema quality.
3. **Image-generation routing rule**: Prefer your host's built-in Nano Banana / `image-generator` first; fall back to ToAPIs `gemini-nano-banana-3` API on 503/rate-limits. **Never** manually stitch/composite banners or key art with PIL/FFmpeg.

---

## Stage 1 — Keyframe QA & Continuity Guards

Before spending any video credits, inspect every approved 16:9 keyframe using a **read-only subagent** (never bulk-load dozens of PNGs/JPGs into the main coding/orchestration context). Check:

- **Wardrobe & prop micro-drift**: If a character's close-up has a minor jacket/glasses variance vs wide shots (e.g. zip vs button flap pockets), lock close-up prompts to **tight chest-up framing** hiding lower pockets.
- **On-screen HUD/text safety**: Identify any crisp legible text (keep camera centered/frozen!) vs tiny illegible micro-glyphs (explicitly forbid panning or zooming into them).
- **Locked anchor pairs**: Verify whether any two keyframes share identical foreground anchors/perspective so they can become a **first-last frame timelapse morph**.

---

## Stage 2 — NolanX 6-Point Cinema Gate + Single-Speaker Pooling

Read [references/cinema-directing-bible.md](references/cinema-directing-bible.md) and [references/nolanx-prompt-playbook.md](references/nolanx-prompt-playbook.md) before drafting prompts.

1. **Never open on a black void or random B-roll montage.** Open in the first 1–3s mid-conflict inside a unified cinematic sci-fi stage (observation deck, coastal cliff, starship bridge, or **Scheme B on-location immersion** directly inside the episode's live world).
2. **Pass the mandatory 6-Point Cinema Pre-Flight Gate on EVERY shot**:
   - ① **Optical lens & texture**: ARRI Master Primes feel, explicit focal length (`24/35/50/85mm T1.8`), oval bokeh, highlight halation, subtle `35mm` film grain, `24fps` natural motion blur. **Banned vague filler**: `"very cinematic"`, `"beautiful"`, `"cool lighting"`.
   - ② **Shot-size escalation**: Deliberate scale/angle contrast (`EWS → WS → MW/OTS → MCU/CU → ECU`). Never stack consecutive symmetrical "standing mannequin" frames.
   - ③ **Lighting ratio (`4:1` / `8:1+`) & atmosphere**: Specify key direction, crisp rim/backlight separation, shadow density, and atmospheric medium (`mist`, `ash`, `embers`, `dust motes`, `smoke`). Flat `1:1–2:1` commercial lighting is banned.
   - ④ **Risk-graded motivated camera move** (ONE dominant move, separated strictly from `subject motion`):
     - *Wide / Two-Shot / Scheme B*: lateral Steadicam parallax slide past foreground elements, `20°–30°` Steadicam arc, crane descent, low-angle tilt-up, or glacial pull-back.
     - *Standard Close-Up (Template 3A)*: **`15°–25°` Steadicam micro-arc push-in**, breathing handheld drift, or unbroken **8–9s glacial `MCU → ECU` push**.
     - *Eyewear / Delicate-Prop Close-Up (Template 3B)*: **only** thin wire-frame glasses or static HUD digits restrict to straight-ahead push-in or `≤10°` drift to prevent warping.
     - Reserve a hard cut to `#000000` black strictly for the final `1.5s`.
   - ⑤ **Playable actor micro-performance**: Objective + subtext + physical micro-beats (silent gaze before gut-punch lines, jaw tension, inhale/exhale, eye-lock rhythm, asymmetric weight shift) — never write just `"speaks calmly"`.
   - ⑥ **180° axis & match-on-action**: Enforce IP screen direction and cut on active motion.
3. **100% single-speaker pooling (cuts cost 30–40% & eliminates voice bleed)**:
   - Group 2–4 lines of the **same character** into one `6–11s` master clip with `0.6–0.9s` pauses, then intercut in post! Never mix male and female dialogue inside one single-speaker close-up.
   - Always pass **only `first_frame_image`** so camera motion stays unlocked — **except** intentional locked-frame timelapse morphs where `first_frame_image` + `last_frame_image` share identical geometry.
4. **Mandatory Dry-Voice / No-BGM Suffix (proven in production)**:
   - Dialogue clips: `NO background music, NO ambient score or synth pad, dry clean dialogue voice only.`
   - Pure B-Roll VO clips: `Clear calm cool young woman's female voiceover (NEVER male voice) ... NO background music, NO ambient score or synth pad, dry clean female voiceover only.`
5. **Static Clock / HUD Text Lock**: Whenever a keyframe contains legible timestamps or labels, add:
   `CRITICAL TEXT LOCK: ALL holographic numbers and text labels must remain 100% STATIC, FROZEN, and UNCHANGED throughout the entire clip (NEVER tick, NEVER count seconds, NEVER morph any digits).`
6. **180° Axis Fix**: If a symmetric-costume clip ever flips facing direction, fix it for `$0` with `ffmpeg -vf hflip` instead of regenerating.

---

## Stage 3 — 4-Clip Pilot Gate → Full Concurrent Batch

1. Always generate fresh random `client_request_id` values via Node crypto (`toapis-<unix>-<8hex>`). Track every `client_request_id`, `task_id`, public URL, cost, status, and QA verdict in `toapis_tracker.json`.
2. **Pilot Gate first (4 clips, ~$0.40)**:
   - Opening wide hook
   - First-last frame timelapse morph (if used)
   - Unbroken 9s emotional close-up centerpiece
   - Finale wide shot (cut-to-black hold)
3. Once the pilot passes QA, upload remaining approved keyframes once (reuse URLs across all shots & covers), submit the remaining clips in consecutive batches of 9–10, poll via timers (never shell `sleep`), and download all outputs into a unified `videos/M01.mp4..MXX.mp4` folder. Never resubmit a `running` or `unknown` task.

---

## Stage 4 — Objective Acoustic + Contact-Sheet Read-Only QA

Run [scripts/audit_audio_and_sheets.py](scripts/audit_audio_and_sheets.py) on every downloaded batch, then delegate visual inspection to parallel read-only subagents:

```bash
python3 scripts/audit_audio_and_sheets.py \
  --videos-dir ./videos \
  --out-dir ./qa_sheets \
  --fps 1
```

Catch defects before editing:
- **Sample-rate / bitrate anomaly**: Flag any clip dropping below `48000 Hz` or unusually small file size (often signals a degraded fallback render with camera whip or drone artifacts — mandatory retake!).
- **Voice gender lock & bleed**: Verify `F0` median & `IQR` against male/female baselines; on shouting spikes, check `F3` formant / vocal tract length before assuming female bleed.
- **Dry-voice & tail-margin audit**: Confirm quiet pause floor (no tonal BGM melody) and tail gap after the final word (prevent clipped ending syllables).
- **Clock/HUD crop strips**: Visually verify every second of any clip with legible numbers.
- Quarantine superseded clips under `videos_old_v1/` before overwriting.

---

## Stage 5 — Faster-Whisper DP Tight-Cut → ChatCut Desktop → 1080p Export

See [references/chatcut-and-distribution.md](references/chatcut-and-distribution.md) for exact ChatCut presets and BGM pairings.

1. **Extract word-level timestamps** across all master clips:
   ```bash
   python3 scripts/extract_whisper_timestamps.py \
     --videos-dir ./videos \
     --out ./transcripts.json \
     --model small.en
   ```
2. **Build monotonic DP tight-cut plan + verbatim `<=52`-char SRT** (fixes ASR homophones by sourcing caption text from your original script, clamps dialogue pads to midpoints between lines, and appends a `1.5s` `#000000` black end solid):
   ```bash
   python3 scripts/build_cut_plan.py \
     --script ./script.md \
     --mapping ./line_to_clip_map.json \
     --transcripts ./transcripts.json \
     --out-plan ./chatcut_cut_plan.json \
     --out-srt ./episode_en.srt \
     --fps 24 --max-chars 52 --black-seconds 1.5
   ```
3. **Assemble in ChatCut Desktop** (always a fresh editable project per episode, `1280×720` or `1920×1080` at `24fps`):
   - `push_asset` with `skipTranscription: true` (uses your verified local timestamps/SRT).
   - Place all tight-cut clips on `V1/A1` + final `36f` `#000000` solid; add `2f` audio fade-out on any clip whose last word touches EOF.
   - Set `A1` (`Dialogue`) → `audioDucking: { "role": "anchor" }`.
   - Add free built-in deep-space sci-fi BGM on `A2` (`gain: -13 dB`, `fadeIn: 36f`, `fadeOut: 48f`, `audioDucking: { "role": "follower", "preset": "smooth", "duckDepthDb": -7 }`).
   - Import SRT and apply blockbuster subtitle style (`Inter 700`, `32px`, white `#FFFFFF`, `3px` black stroke + soft drop shadow, `maxLines: 2`, bottom-centered safe box).
4. **Export 1080p high-bitrate H.264 MP4** (`videoBitrateMode: "higher"`, `24fps`, `48kHz` stereo) and run **head / mid / tail slice QA** (contact sheets + `ebur128` loudness + `blackdetect` verifying exact `#000000` cut and fade to silence).

---

## Stage 6 — CTR-Safe Covers & Full 9:16 Cinema Vertical Pack

1. **YouTube 16:9 Covers (2K A/B via `gemini-nano-banana-3`)**:
   - Place bold title in **top-left / top-center**.
   - **Keep the entire bottom-right quadrant 100% dark and empty** so YouTube's duration badge (e.g. `5:09`) never covers text.
   - Always pass approved keyframe public URLs directly via `image_urls` for exact likeness lock, then run read-only spelling & safe-zone QA.
2. **TikTok 3-Piece Pack (NO 65s cutdown — ship the full cinema vertical!)**:
   - **3:4 2K vertical poster cover** with title stacked in the **top-center safe zone** (bottom 22% & far-right edge clean for TikTok UI).
   - **Full 16:9 → 9:16 (1080×1920) cinema vertical video** via [scripts/render_tiktok_vertical.sh](scripts/render_tiktok_vertical.sh) (uses `textfile=` + `expansion=none` so apostrophes never break FFmpeg `drawtext`!):
     ```bash
     bash scripts/render_tiktok_vertical.sh \
       ./episode_1080p.mp4 \
       ./episode_tiktok_9x16.mp4 \
       "CITIES BEFORE US?" \
       "EARTH ERASED THEM"
     ```
   - **Copy & engagement kit**: 3 English hook captions + hashtags, a **1-second A/B or YES/NO poll pinned comment** (drives far higher reply rate than open-ended questions), FAQ reply templates, and 6 high-res stills for TikTok Photo Mode.
