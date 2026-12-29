# NolanX Prompt Playbook (Muse Video 2 & Nano Banana 3)

Battle-tested templates for sci-fi dialogue episodes. Always insert your IP's verbatim character & axis lock phrases from `BIBLE.md`.

---

## 1. Mandatory Suffixes (Append to Every Video Clip)

- **Character dialogue clip**:
  ```text
  NO background music, NO ambient score or synth pad, dry clean dialogue voice only.
  ```
- **Pure B-Roll voiceover clip**:
  ```text
  NO background music, NO ambient score or synth pad, dry clean female voiceover only.
  ```

> **Why**: Without this suffix, video models often bake soft synth pads or piano beds into clips, causing clashing music keys across cuts when you score the episode in post. With the suffix, silent floors drop to `-65 dB` to `-200 dB`.

---

## 2. Opening Wide Hook (`first_frame_image` only, `7–8s`)

```text
Cinematic sci-fi medium-wide two-shot inside <unified stage overlooking planet/city>.
Slow continuous NolanX dolly push-in along the center axis toward <central hologram>
between the two figures (never zoom tightly into small side HUD cards).
On the <left/right>, <HUMAN_LOCK> leans slightly forward facing <right/left>,
gesturing toward the hologram and asking in a clear natural American male voice:
"<LINE_H1>"
On the <right/left>, <ALIEN_LOCK> listens calmly facing <left/right>.
Smooth photorealistic 35mm cinema look, subtle holographic shimmer, crisp lip-sync.
NO background music, NO ambient score or synth pad, dry clean dialogue voice only.
```

---

## 3. Pooled Single-Speaker Close-Up (`first_frame_image` only, `8–11s`)

Group 2–4 concise lines from the **same speaker** with `0.6–0.9s` pauses, then slice & intercut in post!

```text
Tight chest-up cinematic close-up of <CHARACTER> facing 3/4 screen-<direction> on the <stage>.
<CHARACTER_LOCK>. Keep framing strictly tight chest-up (never pull back to show lower pockets).
Ultra-steady straight-ahead gentle slow dolly push-in ONLY (NEVER orbit, NEVER swing around,
NEVER pan sideways). Character keeps head up and eyes fixed off-screen <direction> throughout
all lines (NO heavy sighs or gasps). Speaks in a <VOICE_LOCK> with clean 0.7-second silent pauses:
(<acting beat 1>) "<LINE_1>"
(<acting beat 2>) "<LINE_2>"
(<acting beat 3>) "<LINE_3>"
Stable glasses/features, crisp lip-sync, 85mm cinema lens.
NO background music, NO ambient score or synth pad, dry clean dialogue voice only.
```

---

## 4. First-Last Frame Timelapse Morph (`first_frame_image` + `last_frame_image`, `10s`)

Only use when both frames share identical perspective & foreground anchors:

```text
Masterpiece locked-frame deep-time geological timelapse morph transitioning seamlessly from
<first frame state> to <last frame state>, no people. Camera remains locked on the shared
foreground anchors with only an ultra-subtle slow forward creep. During the first half,
<stage 1 evolution>. During the second half, <stage 2 evolution spanning the full clip>.
Clear calm cool young woman's female voiceover (NEVER male voice) with a 0.9-second pause:
"<LINE_A>" (brief dramatic pause) "<LINE_B>"
Seamless photorealistic IMAX timelapse.
NO background music, NO ambient score or synth pad, dry clean female voiceover only.
```

---

## 5. Static HUD / Cosmic Clock Text Lock (`8–10s`)

Use whenever the keyframe contains legible timestamps or labels (`11:59:59 PM`, scientific headers, etc.):

```text
CRITICAL TEXT LOCK: ALL holographic clock numbers and text labels—especially "<LABEL_1>",
"<LABEL_2>", "<LABEL_3>"—must remain 100% STATIC, FROZEN, and UNCHANGED as fixed display text
throughout the entire clip (NEVER tick, NEVER count seconds, NEVER change or morph any digits).
```

> **Tip**: Avoid prompting bright sparks or flares right next to digital numbers (they trigger hallucinated digit flips). If one frame flickers on an otherwise perfect clip, patch that static label region from frame 0 in FFmpeg/post for `$0`.

---

## 6. Unbroken 8–9s Emotional Centerpiece (`first_frame_image` only)

```text
Emotional centerpiece 9-second unbroken glacial dolly push-in on <CHARACTER> facing 3/4
screen-<direction>, gliding smoothly from tight chest-up into an intimate eye-level close-up.
For the first 3.5 seconds they remain completely silent, mouth closed, as curiosity dissolves
into quiet awe. Then they exhale softly and whisper in a hushed <VOICE_LOCK>: "<KEY_LINE>"
For the final 3.5 seconds they hold a still, breathless gaze as the camera continues its slow
hypnotic push. Masterpiece 85mm T1.8 cinema portrait, natural lip-sync.
NO background music, NO ambient score or synth pad, dry clean dialogue voice only.
```

---

## 7. Airless Moon vs Dusty Mars B-Roll

- **Moon (airless vacuum)**: explicitly state `completely airless vacuum (ZERO wind, ZERO drifting dust, lunar regolith stays totally static under stark directional sunlight and razor-sharp black shadows)`.
- **Mars (thin wind)**: explicitly state `delicate wisps of fine ochre Martian dust drift softly across the rippled sand dunes under warm low-angle golden sunlight`.

---

## 8. Finale Wide Shot (`first_frame_image` only, `8s`)

```text
Smooth glacial dolly pull-back combined with a subtle sideways parallax drift past <window/planet>.
<ALIEN_LOCK> speaks softly in a clear calm cool young woman's voice (NEVER male voice):
"<PENULTIMATE_LINE>" (1.5-second serene pause) "<FINAL_LINE>"
In the final 1.8 seconds, the camera settles into a dead-still emotional hold on both solitary
silhouettes gazing out into deep space, poised for a sharp cut to black.
```

---

## 9. CTR-Safe Cover Templates (`gemini-nano-banana-3`, `2K`)

### YouTube 16:9 Cover
- Always pass 2–3 approved keyframe URLs in `image_urls` for exact likeness.
- Title in **TOP-LEFT / TOP-CENTER**, short punchy 2–4 words + 2–4 word sub-tag.
- Hard rule: `CRITICAL SAFE ZONE: The entire BOTTOM-RIGHT QUADRANT MUST BE 100% CLEAN DARK NEGATIVE SPACE with ZERO text, logos, or bright graphics so a YouTube timestamp badge never overlaps any letter.`

### TikTok 3:4 Vertical Cover
- Title stacked cleanly in **TOP-CENTER SAFE ZONE** (clear of top 10% and right-edge action rail).
- Hard rule: `Keep the bottom 22% and far-right edge dark and clean with ZERO text so TikTok captions and like icons never cover anything.`
