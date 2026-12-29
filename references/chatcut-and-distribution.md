# ChatCut Desktop Editing & Distribution Reference

## 1. Timeline Spec
- Resolution: `1280×720` (fast responsive editing) → export **`1920×1080` high-bitrate H.264** (`videoBitrateMode: "higher"`, `24fps`, `AAC 48kHz` stereo).
- Ending: append a **`36-frame` (`1.5s`) `#000000` solid** directly after the finale clip's silent hold for a crisp cut to black.
- Micro-fades: add `fadeOutDurationFrames: 2` on any audio slice whose final syllable lands near EOF.

---

## 2. Audio Mixing & Free Built-In Sci-Fi BGM

- **Track `A1` (`Dialogue`)**: `audioDucking: { "role": "anchor" }`
- **Track `A2` (`BGM Sci-Fi`)**: `audioDucking: { "role": "follower", "preset": "smooth", "duckDepthDb": -7 }`
- **Clip gain**: `decibelAdjustment: -13`, `fadeInDurationFrames: 36`, `fadeOutDurationFrames: 48` (36f crossfade when switching tracks at a chapter turn).

Recommended free built-in ChatCut Library tracks (`0 credits`, `voiceSafe: true`):
- `library:music:hidden-signal` (`166.35s`, 68 BPM, analog synth intrigue)
- `library:music:obsidian-void` (`162.11s`, 66 BPM, stark dark-ambient emptiness)
- `library:music:collider-drift` (deep-space pulse)
- `library:music:deep-undertow` (brooding documentary tension)
- `library:music:cryo-monolith` (`147.15s`, 74 BPM, austere sci-fi hardware/narration)

Target mix check (via `preview_timeline views:["sound"]` & `ebur128`):
- Zero clipped samples (`true peak < -1.0 dBTP`).
- Voice-to-BGM clarity margin: **`15–20 dB`** (`p90` speech vs `p10` quiet/BGM floor).
- Tail fades cleanly below `-80 dB` across the final `1.5s` black solid.

---

## 3. Cinema English Subtitles Preset

Keep every card **`<=52` chars** (renders cleanly as 1–2 lines, never 3+!). Always source wording from the **original script** rather than raw ASR text to eliminate homophone typos.

```json
{
  "style": {
    "align": "center",
    "color": "#FFFFFF",
    "fontFamily": "Inter",
    "fontSize": 32,
    "fontStyle": { "variant": "normal", "weight": "700" },
    "fontWeight": "700",
    "letterSpacing": 0.5,
    "lineHeight": 1.2,
    "maxLines": 2,
    "punctuationMode": "all",
    "strokeColor": "#000000",
    "strokeWidth": 3,
    "textShadow": "0 1.6px 2.1px rgba(0, 0, 0, 0.75), 0 3.3px 5.8px rgba(0, 0, 0, 0.71), 0 4.9px 11.5px rgba(0, 0, 0, 0.48)",
    "verticalAlign": "flex-end"
  },
  "layout": { "left": 192, "top": 617, "width": 896, "height": 45 }
}
```

---

## 4. Final Export QA Checklist

Slice 3 short clips (`head: 0–35s`, `mid: ~40%`, `tail: last 35s`) + 4 contact sheets (including the timelapse morph & ending black cut):
- [ ] Subtitles strictly `<=2` lines, centered, high contrast, zero typos, zero clipping.
- [ ] Opening hook starts in-scene (no black void, no random montage).
- [ ] Emotional centerpiece push-in intact; timelapse tail trimmed clean.
- [ ] Sharp cut to pure `#000000` black for final `~1.5s` (`blackdetect`).
- [ ] Zero clipped PCM samples; BGM clearly underneath speech; smooth fade to digital silence.

---

## 5. TikTok 3-Piece Distribution Pack (No 65s Cutdown)

1. **3:4 2K Vertical Cover** — title in top-center safe zone, bottom 22% & far-right dark.
2. **Full 1080×1920 9:16 Cinema Vertical Video** — blurred dark backdrop + uncropped centered 16:9 frame + top 2-line hook title rendered via `scripts/render_tiktok_vertical.sh` (`textfile=` + `expansion=none`).
3. **Copy & Engagement Kit**:
   - 3 English hook caption options + relevant tags (`#scifi #deeptime #silurianhypothesis #spacefacts`).
   - **Low-friction A/B or YES/NO poll pinned comment** (beats open-ended questions for first-wave replies).
   - 3 in-character FAQ reply scripts.
   - 6 high-res 16:9 hero stills for next-day TikTok Photo Mode carousel.
