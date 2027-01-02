# US Living-Room TV Production, Audio & Mastering Pipeline (v3.5 Battle-Tested)

> **Origin**: Distilled from real YouTube Studio analytics, a 4-episode + 5-ChatCut-draft post-mortem audit, and permanent production quality rules.

---

## 1. Verified US YouTube Audience Profile (Why Prestige Pacing Beats Shorts Gimmicks)

Live channel analytics (28-day snapshot):
- **Device**: **`73.3%` TV watch time** (living-room big screen!) → Demands crisp 1080p/4K detail, calm camera poise, clear subtitle contrast, and zero jarring flash cuts.
- **Demographics**: **`89.4%` Male**, **`75.9%` age 45+** (55–64: `27.0%`, 65+: `25.8%`, 45–54: `23.1%`), **`~69%` Tier-1 English markets** (US `52.7%` / UK `7.2%` / CA `5.7%` / AU `3.1%`).
- **Retention Opportunity**: **`98.9%` New viewers / `0.0%` Core returning** → Always weave serialized lore callbacks, consistent character traits, and cliffhanger world-building hooks to convert first-time viewers into subscribers and returning fans.
- **#1 Verified Hit Benchmark (`EP04`: *An Alien Explains Why They Never Invaded Earth*)**: **`9,084` views**, **`6.9%` CTR**, **`74.4%` 0:30 retention**, **`55%–57%` AVD**, **`98.8%` likes**, **`+41` subs**.
- **Monetization Alert**: One older upload (*Less than 0.1% of species ever fossilize*) triggered a limited-ad warning. Avoid graphic violence, gore, self-harm, extreme horror imagery, or sensitive symbols in prompts, thumbnails, and titles.

---

## 2. 4-Episode Post-Mortem Ironclad Laws (Fix Every Verified Failure)

Auditing `EP02 / EP03 / IP3 EP01 / IP2 1229` vs. the stronger `1227` Mars sample exposed 5 root causes — permanently banned here:

| Old Failure Caught | Permanent v3.5 / v2.0 Counter-Rule |
| :--- | :--- |
| **80–100% talking-head / two-shot lock** | Pure spectacle / environment / macro **B-Roll MUST hit `40%–50%` of runtime**. Every core location ships with 3-angle empty plates + matched OTS + CUs + **`>=4` dedicated `2–3s` `SILENT REACTION (MOUTH CLOSED)`** shots (`>=10` OTS total). |
| **Spring-bounce snap-back & time rewind** | NEVER generate multiple slow push-ins from the same static first frame and intercut them adjacently (caused 7 size-jumps in 24s on EP02 & meteor/croc resets). **Adjacent Anchor IDs must have `0` duplicates.** 1 dominant move + 1 action per shot. |
| **Teleporting, sitting/standing jumps & outfit drift** | Enforce the **4 Continuity Ledgers**. Never teleport between sun-bridge and glass tower inside 12s; lock standing vs. seated posture per scene; keep glasses/jacket/braids locked. |
| **Machine-gun cuts, `0.00s` audio bleed & voice-actor roulette** | Cut 30% of pointless 1s filler nods. Average shot **`4–6s`** (**45–60 shots** for 5 min, never 153 cuts). **Zero `0.00s` zero-gap hard cuts** — keep breath margins + 2–4f fades. Never raw-stitch random native-TTS takes that change actors mid-video. |
| **720p ChatCut canvas, `-19 LUFS`, 0 SFX & `3.4s` dark frames** | Build ChatCut timeline directly at **`1920×1080` or `3840×2160` 24fps**. Add real SFX + Room Tone + mood-matched BGM. Master linearly to **`-14 LUFS / -1.5 dBTP`**. Block `>=1.8s` frames that are `>90%` pure black. Restore `1227`-style dual-color keyword-highlight subtitles. |

### 3-Tier Glitch Triage & 2-Strike Rule
- **Tier 1 (Minor — edge blip / 1f blink)**: Trim out cleanly in edit; zero reshoot spend.
- **Tier 2 (Moderate — lip wobble / hand drift / background flicker)**: Cover cleanly with motivated B-Roll or listener reaction shot.
- **Tier 3 (Severe — wrong identity / teleport / back glow / voice swap)**: Reshoot **at most 2 times**; after 2 failures, redesign blocking/angle/prompt rather than burning credits blindly.

---

## 3. 4-Track Audio Architecture & Pre-Climax Silence

### Voice Consistency Gate
- Use a **locked TTS voice** OR verify same-character native video dialogue has **fundamental frequency (F0) drift `<=15 Hz`** across stitched mother clips.
- Every video generation prompt MUST carry one of the **3 explicit voice mode tags** and end with dry-voice hygiene:
  - `[VOICE MODE: SPEAKING ON SCREEN]` — single speaker lip-sync ONLY; all others silent with mouth closed.
  - `[VOICE MODE: SILENT REACTION — MOUTH CLOSED]` — zero speech, zero lip motion.
  - `[VOICE MODE: VOICEOVER — NO SPEAKER ON SCREEN]` — explicit gender lock (especially critical on IP 3!).
  - **Mandatory dry suffix**: `NO background music, NO ambient score or synth pad, dry clean dialogue voice only.`

### Mandatory 4-Track Timeline
1. **Track 1 — Dialogue / VO**: Clean dry voice, breath-preserving cuts (`0.45s` middle-trim rule when tightening pauses), `2–4` frame crossfade/fade on every splice (**zero `0.00s` butt cuts**).
2. **Track 2 — Continuous Room Tone / Ambience Bed**: Subtle location-matched bed spanning **both dialogue and B-Roll cuts** (prevents the "dead-air cliff" between talking head and void shot).
3. **Track 3 — Action & Transition SFX**: Subtle mechanical hums, ocean surf, wind gust, low sub-bass rise, impact shockwave (vacuum space hits = deep internal sub-rumble/silence, never cartoonish air swooshes).
4. **Track 4 — Mood-Segmented BGM**: Segmented by emotional turn (**never upbeat pizzicato under apocalypse/dark forest**). Insert **`1.0–1.5s` smooth `25ms`-ramped vacuum silence** right before the climax reveal; **fade music out smoothly** before the closing `1.5s` `#000000` black card.

---

## 4. Native 1080p / 4K Living-Room TV Mastering Workflow

1. **Cost-Smart 4K Delivery Path** (recommended default):
   - Generate base footage with `muse-video-2` `720p` (`\$0.012/s`) — optionally upgrade the **8 hero space/spectacle B-Roll shots** to ToAPIs `MiniMax-H3` native **`2K`** (`\$0.057/s`).
   - Edit clean picture + 4-track audio in ChatCut on native **`1920×1080` 24fps** timeline → export **clean un-subtitled master**.
   - Upscale clean master via **Xiaoyunque `video-super-resolution` (`2k` or `4k`)** — OR zero-cost **`Lanczos 4K + subtle 35mm grain`** (unlocks YouTube's higher-bitrate VP9/AV1 TV encode).
   - Bring back into a **`3840×2160` 24fps** ChatCut timeline → apply **`1227`-style dual-color keyword-highlight subtitles** synced strictly to spoken onset (**never pre-spoil whole sentences ahead of speech!**).
2. **Mandatory Final Master Check (`master_finishing.py` / FFmpeg)**:
   - Lossless `-c:v copy` audio mastering to **`-14 LUFS / -1.5 dBTP`** linear target.
   - Scan and block invisible letterbox black bars and **`>=1.8s` continuous `>90%` pure black frames** (excluding intentional closing `1.5s` end black card).
   - Confirm **`00:00.2`** active hook onset (no black fade-in delay).

---

## 5. Tool Routing & Hard Exclusions (Permanent Rules)

- **Image Generation Priority (3-Tier Zero-Waste Cascade)**:
  1. **Built-in `image-generator` (Nano Banana / Nano Banana Pro)** first — best for character-consistent keyframes & turnaround sheets.
  2. **Local `codex` CLI (`Logged in using ChatGPT` built-in `image_generation`)** — zero extra API spend! Ideal fallback on Nano Banana 503/rate-limit AND strong primary for empty location plates, cosmic B-Roll, and thumbnail layouts. *(Verified 2027-01-02: `codex exec --skip-git-repo-check --ephemeral --approve-for-me -C "<out_dir>"`, `1664×936` exact 16:9 PNG in ~1 min, QC PASS.)*
  3. **ToAPIs `gemini-nano-banana-3` API** paid fallback ONLY when both built-in Nano Banana and local `codex` CLI are unavailable.
  4. **NEVER** manually composite covers, banners, or keyframes with PIL / FFmpeg.
- **Hard Exclusions (NEVER Do These)**:
  - **NO `1.5s` static poster intro** (`prepend_4k_poster_lossless.py` retired — destroys `0–3s` hook).
  - **NO 65s TikTok highlight cutdown** (TikTok package = `3:4` 2K cover + **full 9:16 cinema reframe** + copy/pinned poll/6 stills only).
  - **NO vertical short-drama soap tropes** (`打脸三件套` / screaming melodrama).
  - **NO static locked talking-head cameras** or unmotivated cross-location jumps.
  - **NO monetization-risk visuals** (gore, dismemberment, graphic self-harm, hate symbols, nudity).
