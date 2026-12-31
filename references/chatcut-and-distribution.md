# ChatCut Desktop Editing, Audio Mastering & Distribution Reference (v3.5)

## 1. Timeline Spec (1080p Native — Zero Upscale!)
- Resolution: **`1920×1080` native** (NEVER edit on `1280×720` and upscale on export!), `24fps`, H.264 high-bitrate (`videoBitrateMode: "higher"`), `AAC 48kHz` stereo, explicit `BT.709` color tags.
- **No Static Poster Intro**: NEVER prepend a `1.5s` static title/poster card before frame 0 (destroys YouTube 0–3s hook retention).
- **Audio Splice Guard (NO `0.00s` Hard Cuts!)**: Leave **`0.4–1.2s` natural breathing/reaction pauses** on dramatic beats using J/L cuts over B-Roll or silent reaction shots. Apply **`2–4` frame fade-in / fade-out crossfades** on every spoken edit boundary to eliminate leaked end syllables (`"-ly"`, `"s"`, `"k"`).
- Ending: Let finale dialogue and music **fade smoothly over `1.0–1.5s`** before cutting into a **`36-frame` (`1.5s`) `#000000` solid** — never chop loud music abruptly on black!

---

## 2. 4-Track Cinema Audio Architecture (No Naked AI Clips!)

| Track | Role | Mixing Rules |
| :--- | :--- | :--- |
| **`A1 Dialogue`** | Anchor speech | `audioDucking: { "role": "anchor" }`. Reject/re-voice clips where character median F0 drifts **`>15 Hz`** across shots. |
| **`A2 Ambience (Room Tone)`** | Continuous world bed | Subtle wind/hull/ocean/rain bed running continuously underneath **both dialogue AND B-Roll** — eliminates jarring "cliff ↔ vacuum booth" noise drops! |
| **`A3 SFX & Transitions`** | Spectacle & tension | Motivated impacts, volcanic rumble, rain, low risers, subtle whooshes (never silent meteors or silent lava). |
| **`A4 Mood-Matched Segmented BGM`** | Emotional score | `follower` (`preset: "smooth"`, `duckDepthDb: -7`, gain `-12` to `-15 dB`, `36f` crossfade on chapter shifts). **NEVER** score extinction/dark-forest dread with upbeat plucky vlog strings! |

### Pre-Climax Silence Vacuum (Optional Emotional Weapon)
- Before the biggest reveal, drop `A2–A4` smoothly into **`1.0–1.5s` near-silence** using a **`25ms` linear fade ramp** (NEVER a 0ms step cut, which clicks/pops!). Implemented cleanly in `scripts/master_finishing.py`.

Recommended free built-in ChatCut Library tracks (`0 credits`, `voiceSafe: true`, match mood strictly!):
- `library:music:obsidian-void` (`162.11s`, 66 BPM — dread, dark forest, deep emptiness)
- `library:music:deep-undertow` (brooding documentary tension, extinction pressure)
- `library:music:hidden-signal` (`166.35s`, 68 BPM — subtle analog intrigue, revelations)
- `library:music:cryo-monolith` (`147.15s`, 74 BPM — austere cosmic scale, monolith wonder)
- `library:music:collider-drift` (deep-space pulse — avoid during quiet tragic endings)

---

## 3. Master Finishing & Automated Audit (`scripts/master_finishing.py`)

Every exported master MUST pass this automated gate before upload:

```bash
# 1. Read-only audit: letterbox bars + >=1.8s dark outages (outside final 2.5s) + LUFS/TP
python3 scripts/master_finishing.py --input master.mp4 --audit-only --report-path audit.json

# 2. Lossless audio mastering to YouTube -14 LUFS / -1.5 dBTP (optional 25ms-ramped silence vacuum)
python3 scripts/master_finishing.py \
  --input master.mp4 \
  --output master_finished.mp4 \
  --vacuum-start 228.5 --vacuum-dur 1.3

# 3. Optional video cleanup (crop hidden letterbox to 16:9 + uniform micro-grain + explicit BT.709)
python3 scripts/master_finishing.py \
  --input master.mp4 \
  --output master_finished.mp4 \
  --grade neutral-cinema --target-width 1920 --target-height 1080
```

Target mix standards:
- Integrated loudness: **`-14.0 LUFS`** (audit PASS range: **`-15.5` to `-13.0 LUFS`** — NOT `-19.7 LUFS`!).
- True peak: **`<= -1.5 dBTP`** (hard fail above `-1.0 dBTP`).
- Voice-to-BGM clarity margin: **`15–20 dB`**.
- Zero unintentional dark/black outages `>=1.8s` (watch out for overly dark space B-Roll like faint crescent moons!).
- Zero hidden top/bottom letterbox bars (`>=6px`).

---

## 4. Dual-Color Keyword-Highlight Cinema Subtitles (`1227` Prestige Look)

- **Style**: Restore the `1227` high-retention look — crisp **white bold primary text (`#FFFFFF`)** + **warm amber-gold (`#FFD166`) or ice-cyan (`#7DD3FC`) highlight** on key numbers/twist words (`99%`, `96%`, `4%`, `18,000 years`, `scheduled purge`, `stay quiet`).
- **Readability on bright scenes** (salt flats, overcast walls, sunlight): heavier black stroke/drop shadow or subtle semi-transparent dark backdrop pill so contrast never drops.
- **Line & timing discipline**:
  - Strictly **`<=2` lines** and **`<=52` chars** per card, sourced from the **original script** (zero ASR typos).
  - **Pop IN on exact spoken onset** — **NEVER** pop a full sentence on screen before the actor begins speaking (no spoil-ahead subtitles).
  - Avoid ultra-short `<0.5s` flash cards; hold brief punchlines cleanly for readability.

```json
{
  "style": {
    "align": "center",
    "color": "#FFFFFF",
    "highlightColors": ["#FFD166", "#7DD3FC"],
    "fontFamily": "Inter",
    "fontSize": 48,
    "fontStyle": { "variant": "normal", "weight": "700" },
    "fontWeight": "700",
    "letterSpacing": 0.5,
    "lineHeight": 1.2,
    "maxLines": 2,
    "punctuationMode": "all",
    "strokeColor": "#000000",
    "strokeWidth": 4,
    "textShadow": "0 2px 4px rgba(0, 0, 0, 0.85), 0 5px 12px rgba(0, 0, 0, 0.72), 0 8px 20px rgba(0, 0, 0, 0.52)",
    "verticalAlign": "flex-end"
  },
  "layout": { "left": 240, "top": 910, "width": 1440, "height": 90 }
}
```
*(Coordinates calibrated for native **`1920×1080`** timeline.)*

---

## 5. Final Export QA Checklist (Mandatory Before Publishing)

Slice 3 short clips (`head: 0–35s`, `mid: ~40%`, `tail: last 35s`, each `<=40 MB`) + run `scripts/master_finishing.py --audit-only`:
- [ ] Timeline is native **`1920×1080` 24fps** (not 720p upscaled).
- [ ] Pure B-Roll ratio `40%–50%`; zero `40s+` talking-head deserts; no adjacent same-frame snap-back jumps.
- [ ] 0–3s starts immediately in-scene with visual spectacle + hook line (no black void, **no `1.5s` static poster intro**).
- [ ] 4-ledger continuity intact (no teleporting locations/postures, no outfit swaps, no crying-to-blank-stare cuts).
- [ ] Zero `0.00s` audio bleed / cut-off syllables; continuous room-tone ambience across B-Roll cuts; mood-matched BGM.
- [ ] `master_finishing.py --audit-only` returns **`PASS`**: `-15.5..-13.0 LUFS`, `TP <= -1.0 dBTP`, `0` letterbox bars, `0` unintended `>=1.8s` dark outages.
- [ ] Smooth `1.0–1.5s` audio fade-out before final `1.5s` `#000000` card.
- [ ] Dual-color keyword-highlight subtitles `<=2` lines, readable over bright backgrounds, synced to onset (no spoil-ahead pop).

---

## 6. TikTok 3-Piece Distribution Pack (No 65s Cutdown)

1. **3:4 2K Vertical Cover** — title in top-center safe zone, bottom 22% & far-right dark.
2. **Full 1080×1920 9:16 Cinema Vertical Video** — blurred dark backdrop + uncropped centered 16:9 frame + top 2-line hook title rendered via `scripts/render_tiktok_vertical.sh` (`textfile=` + `expansion=none`).
3. **Copy & Engagement Kit**:
   - 3 English hook caption options + relevant tags (`#scifi #deeptime #silurianhypothesis #spacefacts`).
   - **Low-friction A/B or YES/NO poll pinned comment** (beats open-ended questions for first-wave replies).
   - 3 in-character FAQ reply scripts.
   - 6 high-res 16:9 hero stills for next-day TikTok Photo Mode carousel.
