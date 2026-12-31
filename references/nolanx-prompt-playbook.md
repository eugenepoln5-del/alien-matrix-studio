# NolanX Prompt Playbook v3.5 (Muse Video 2 & Nano Banana)

> **MANDATORY PREREQUISITE (v3.5)**: Read [`cinema-directing-bible.md`](./cinema-directing-bible.md) first! Every prompt below must pass the **8-Point Cinema Pre-Flight Checklist** (optical lens + DoF, shot-size escalation & `<=12%` scale anchor, `4:1`/`8:1+` lighting ratio, 1 action + 1 monotonic camera move, playable micro-beats, 180° axis + dry audio, 4-ledger continuity, and anti-ping-pong + 3-mode voice tagging).

Battle-tested templates for sci-fi dialogue episodes. Always insert your IP's verbatim character & axis lock phrases from `BIBLE.md`.

---

## 1. Mandatory Suffixes & 3-Mode Voice Tagging

Append one dry-audio suffix to EVERY video clip (prevents clashing baked-in synth keys and keeps silent floors clean at `-65 dB` to `-200 dB`):

- **Character dialogue clip (`SPEAKING`)**:
  ```text
  [VOICE MODE: SPEAKING ON SCREEN] Clear lip-sync by <CHARACTER> ONLY. All other characters listen silently with mouth closed. NO background music, NO ambient score or synth pad, dry clean dialogue voice only.
  ```
- **Silent reaction shot (`SILENT REACTION`)**:
  ```text
  [VOICE MODE: SILENT REACTION — MOUTH CLOSED] ZERO spoken dialogue, ZERO lip movement, mouth stays naturally closed throughout. Natural breathing, eye-blink, and subtle emotional shift only. NO background music, NO ambient score or synth pad, clean room silence only.
  ```
- **Pure B-Roll voiceover clip (`VOICEOVER`)**:
  ```text
  [VOICE MODE: VOICEOVER — NO SPEAKER ON SCREEN] <GENDER_LOCK> voiceover only (e.g., Clear calm cool young woman's voice, NEVER male voice). No talking faces on screen. NO background music, NO ambient score or synth pad, dry clean voiceover only.
  ```

> **Voice Consistency Rule**: Always run `scripts/audit_audio_and_sheets.py` across generated clips. If the same character's median F0 drifts **`>15 Hz`** across clips (sounds like a different voice actor), switch to unified TTS voiceover over reaction/B-Roll shots or regenerate that clip.

---

## 2. Opening Wide Hook (`first_frame_image` only, `7–8s`)

```text
Cinematic 35mm anamorphic medium-wide two-shot (ARRI Master Primes feel, subtle 35mm film grain,
natural 24fps motion blur, 4:1 dramatic lighting ratio) inside <unified stage overlooking planet/city>.
Camera motion: slow continuous Steadicam 20-degree arc push-in gliding past subtle foreground
<glass ribs / dust motes / mist> toward the tension between the two figures (never zoom tightly
into small side HUD cards).
Lighting & atmosphere: <key direction>, crisp rim light separating hair/shoulders from deep smoky
shadows, <haze/embers/mist> drifting softly through the light beam.
Subject motion: On the <left/right>, <HUMAN_LOCK> leans slightly forward with asymmetric posture,
jaw tense, eyes locked on the alien, asking urgently in a <HUMAN_VOICE_LOCK>:
"<LINE_H1>"
On the <right/left>, <ALIEN_LOCK> holds quiet commanding stillness facing <left/right>, subtle
micro-blink before responding.
Highlight bloom and halation on bright edges, crisp lip-sync.
NO background music, NO ambient score or synth pad, dry clean dialogue voice only.
```

---

## 2B. Scheme B On-Location Immersive Two-Shot (`first_frame_image` only, `6–10s`)

Use when both characters stand directly inside prehistoric/cosmic/apocalyptic environments:

```text
Prestige 50mm T2.0 anamorphic medium-wide two-shot (2.35:1 intent, ARRI Master Primes texture,
subtle 35mm film grain, organic halation, 8:1 moody contrast) set directly inside <location>.
Camera motion: slow lateral Steadicam parallax slide drifting <left-to-right / right-to-left> past
foreground <rock edge / embers / mist / ferns> (ONE dominant move only; keep horizon steady).
Lighting & atmosphere: <motivated key from fire/sky/magma/caustics>, wrapping natural rim light
across both characters' hair, faces, and outerwear; <drifting ash / sea-snow / rain / windblown
spores> moving naturally across foreground and background depth planes.
Subject motion (asymmetric, non-mannequin): On screen-<left/right>, <CHAR_A_LOCK> <crouches / rests
hand on rock / shifts weight leaning forward>, eyes darting briefly toward <environmental threat>
then locking onto <CHAR_B>. On screen-<right/left>, <CHAR_B_LOCK> holds composed grounded stillness
facing screen-<opposite>, hair and cloth responding realistically to wind/environment.
<SPEAKER> speaks in a <VOICE_LOCK> (clean 0.7s silent reaction beat between lines):
"<LINE_1>"
NO background music, NO ambient score or synth pad, dry clean dialogue voice only.
```

---

## 2C. Matched-Lighting Over-the-Shoulder (`OTS`, `first_frame_image` only, `6–8s`)

Restores physical proximity and spatial cinema lost when cutting isolated floating close-ups:

```text
Prestige 50mm T2.0 ARRI Master Primes over-the-shoulder (OTS) shot anchored inside the EXACT same
<location, weather, and lighting ratio> as the scene's establishing two-shot.
Foreground: softly blurred back-edge of <LISTENER_SHOULDER_AND_HAIR_EDGE> occupying the extreme
<left/right> 20% of frame to lock spatial axis and depth.
Midground in crisp focus: <SPEAKER_LOCK> facing 3/4 screen-<direction>, matching exact wardrobe,
glasses shape, standing/seated posture, and emotional continuity from the previous shot.
Camera motion: subtle slow forward push-in or gentle lateral drift staying cleanly behind the
listener's shoulder line (ONE dominant move only; zero horizon tilt).
Lighting & atmosphere: identical key/rim direction and <mist/ash/rain/dust> as the wide shot.
[VOICE MODE: SPEAKING ON SCREEN] <SPEAKER> speaks in a <VOICE_LOCK> with 0.6s head/tail handles:
"<LINE>"
All foreground edges stay still; crisp lip-sync, 35mm film grain, organic halation, 24fps blur.
NO background music, NO ambient score or synth pad, dry clean dialogue voice only.
```

---

## 2D. Silent Reaction Shot Pool (`2–3s` usable, generate `4–5s`, `MOUTH CLOSED`)

Cheap high-leverage coverage to overlay on J/L audio edits, hide splice points, and give gut-punch reveals real emotional weight:

```text
Intimate 85mm T1.8 ARRI Master Primes tight reaction close-up of <LISTENER_LOCK> inside the same
<location, weather, lighting ratio> facing 3/4 screen-<direction> toward the off-screen speaker.
Camera motion: gentle breathing handheld drift (or <=10-degree slow arc push-in if eyewear worn).
Acting beat (silent): hears devastating news off-screen — tiny inhale, brow tightens faintly,
eyes flick down briefly then lock back in with quiet dread.
[VOICE MODE: SILENT REACTION — MOUTH CLOSED] ZERO spoken dialogue, ZERO lip movement, mouth stays
naturally closed throughout. Clean room silence, NO background music, NO ambient score or synth pad.
```

---

## 2E. 3-Angle Empty Scene Keyframe Trio & Reverse-Angle Flip (`Nano Banana`)

Generate empty environment plates FIRST so every OTS/CU shares one believable world (zero teleporting between sun bridges and overcast towers):

- **Plate A (Master Wide / Front Axis)**: `No people. Empty <location> viewed facing <compass direction>, <time of day & weather>, 4:1–8:1 key/rim light coming from screen-left, <foreground depth anchors>. 35mm anamorphic cinema plate, subtle film grain.`
- **Plate B (Reverse Angle — Geometric Flip)**: Pass Plate A as reference and state explicitly: `No people. Exact 180-degree reverse camera angle inside the SAME <location, identical weather and time of day>. Geometrically flipped background: structures/light previously on screen-left are now on screen-right, key light now rakes from screen-right matching the physical sun/window/fire source. Zero new architecture or weather change.`
- **Plate C (Awe Scale Establishing `EWS`)**: `Extreme wide establishing view of <location>, vast geological/cosmic scale, exact matching sky and palette, designed for human silhouettes <=12% frame height.`

---

## 3. Single-Speaker Close-Up (Risk-Graded, `first_frame_image` only, `6–9s`)

> **⚠️ CRITICAL ANTI-PING-PONG WARNING (v3.5)**:
> - **NEVER** reuse 2 dark-studio close-ups across unrelated outdoor/ship scenes (causes instant teleporting & outfit drift). Match lighting and environment to the scene's 3-angle plates!
> - **NEVER** intercut two different clips that start from the **exact same static first frame** back-to-back (causes jarring camera "snap-back" and background time-reversal like falling meteors or crocodiles resetting). Always interpose a **B-Roll cutaway, OTS, or silent reaction shot** between clips from the same anchor frame!
> - Keep clips concise (1–2 lines per beat with **`0.5–1.0s` head/tail trim handles**) instead of cramming 4 lines that force `0.00s` zero-gap cuts.

### 3A. Standard Unobstructed Cinema Close-Up (Default — Dynamic & Film-Like!)
```text
Intimate 85mm T1.8 ARRI Master Primes MCU-to-CU of <CHARACTER> facing 3/4 screen-<direction> on
the <stage>, oval bokeh background, subtle 35mm film grain, organic highlight halation, 4:1–8:1
dramatic lighting ratio with crisp backlight rim on hair and cheek against deep shadow on the far side.
<CHARACTER_LOCK>. Keep framing strictly tight chest-up.
Camera motion: smooth 15-to-25-degree Steadicam micro-arc push-in wrapping gently around the
subject's eyeline (OR subtle breathing handheld drift) — alive and motivated, never dead-locked.
Subject motion & acting: Character maintains off-screen <direction> eye-line with subtle playable
beats (tiny inhale, jaw set, momentary flicker of awe/warning, soft blink rhythm). Speaks in a
<VOICE_LOCK> with clean 0.7-second silent pauses:
(<acting beat 1: e.g., low warning stare>) "<LINE_1>"
(<acting beat 2: e.g., slight lean in, quiet certainty>) "<LINE_2>"
(<acting beat 3: e.g., calm stillness as eyes harden>) "<LINE_3>"
Crisp lip-sync, natural 24fps motion blur, <subtle wind/atmosphere drifting softly in background>.
NO background music, NO ambient score or synth pad, dry clean dialogue voice only.
```

### 3B. Eyewear / Delicate-Prop Safe Close-Up (Only for Thin Glasses or Frozen Digits)
```text
Intimate 85mm T1.8 ARRI Master Primes tight chest-up close-up of <CHARACTER> facing 3/4
screen-<direction> on the <stage>, oval bokeh background, subtle 35mm film grain, organic halation,
4:1–8:1 sculpted key/rim contrast with <motivated light reflection gently grazing glasses>.
<CHARACTER_LOCK>. Keep framing strictly tight chest-up (never pull back to show lower pockets).
Camera motion: ultra-steady straight-ahead gentle slow dolly push-in (or <=10-degree subtle lateral
drift) to keep thin eyewear frames/details razor-stable without warping.
Subject motion & acting: Head held steady facing off-screen <direction>, playable micro-expression
arc across eyes, brows, and breath (NO heavy gasps). Speaks in a <VOICE_LOCK> with clean 0.7-second
silent pauses:
(<acting beat 1>) "<LINE_1>"
(<acting beat 2>) "<LINE_2>"
(<acting beat 3>) "<LINE_3>"
Stable glasses/features, crisp lip-sync, 24fps natural motion blur.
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
screen-<direction>, gliding smoothly from MCU into an intimate eye-level ECU on an 85mm T1.8
ARRI Master Primes lens (oval bokeh, subtle 35mm film grain, highlight halation, 8:1 chiaroscuro
lighting ratio with crisp cool rim separating hair/shoulder from deep shadow).
For the first 3.5 seconds they remain completely silent, mouth closed, as curiosity dissolves
into quiet awe (tiny micro-blink, breath steadying, jaw relaxing). Then they exhale softly and
whisper in a hushed <VOICE_LOCK>: "<KEY_LINE>"
For the final 3.5 seconds they hold a still, breathless gaze as the camera keeps gliding forward.
Natural 24fps motion blur, authentic lip-sync.
NO background music, NO ambient score or synth pad, dry clean dialogue voice only.
```

---

## 7. Airless Moon vs Dusty Mars B-Roll

- **Moon (airless vacuum)**: explicitly state `completely airless vacuum (ZERO wind, ZERO drifting dust, lunar regolith stays totally static under stark directional sunlight and razor-sharp black shadows)`.
- **Mars (thin wind)**: explicitly state `delicate wisps of fine ochre Martian dust drift softly across the rippled sand dunes under warm low-angle golden sunlight`.

---

## 8. Finale Wide Shot (`first_frame_image` only, `8s`)

```text
Smooth glacial 35mm anamorphic dolly pull-back combined with subtle sideways parallax drift past
<window/planet/cliff edge> (ARRI Master Primes look, 8:1 somber lighting ratio, rim-lit silhouettes,
fine 35mm film grain, drifting atmospheric haze/dust).
<ALIEN_LOCK> speaks softly in a <ALIEN_VOICE_LOCK>:
"<PENULTIMATE_LINE>" (1.5-second serene pause, subtle stillness) "<FINAL_LINE>"
In the final 1.8 seconds, the camera settles into a dead-still emotional hold on both solitary
silhouettes dwarfed by deep space/horizon, poised for a sharp cut to black.
NO background music, NO ambient score or synth pad, dry clean dialogue voice only.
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
