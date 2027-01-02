# Anti-Green-Screen Blocking & Cinema Directing Playbook

> Adapted under CC BY 4.0 from `smixs/visual-skills` (Author: **Serge Shima** — `https://t.me/aimastersme` · `https://sergeshima.com` · `https://aimasters.me`, Source: `https://github.com/smixs/visual-skills`).

---

## 1. The 5 Physical Grounding Laws (Kill the "Sticker on Wallpaper" Look)

**Why AI dialogue looks like green screen**: Characters stand immobile facing each other, never touch the environment, share zero foreground depth obstruction, and feel unaffected by wind, glare, temperature, or gravity.

**Hard Rule**: Every live character shot MUST include **at least 2 of these 5 physical anchors**:

| # | Grounding Law | Concrete On-Screen Evidence |
| :---: | :--- | :--- |
| **1** | **Tactile Contact / Active Prop** | Hand grips cold steel rail, fingers wipe condensation off glass pane, palm braces on volcanic basalt, boot crunches gravel, thumb pins fluttering printout against wind, sets glass/tablet down hard. |
| **2** | **Purposeful Locomotion (Walk-and-Talk)** | 2–3 motivated steps along curved corridor, leaning toward/away from edge, edging closer to claim space, stepping out of shadow into key light. Always specify **6-input blocking** (see §2). |
| **3** | **Environmental Pushback on Actor** | Sea wind whipping collar/hair asymmetrically, mist/rain droplets beading on jacket, harsh glare making human squint or raise a hand, cold breath vapor, moving dish/cloud shadow sweeping across cheekbones. |
| **4** | **3-Layer Depth Sandwich** | Physical **Foreground** obstruction/frame (blurred glass rib, steel truss, railing edge, mist layer, listener shoulder) → **Midground** interacting actor → **Background** visual stake. |
| **5** | **Desire-Driven Power Staging** | Standing over seated, doorway control, partial reflection in glass (psychological distance), conflicting torso angle (*"edges toward the exit, shoulder still turned back"*). **Anti-twin sync**: *"Their movements are not synchronized."* |

### Bad vs. Good Sci-Fi Dialogue Rewrites

| ❌ Sticker / Green-Screen Prompt | ✅ Grounded Cinema Prompt (v3.5 + Blocking) |
| :--- | :--- |
| *"Both stand inside observation deck overlooking Earth. Human asks why space is empty. Alien listens calmly."* | *"Slow 50mm dolly slide behind a dark titanium glass rib (FG). Midground: Human steps closer to the floor-to-ceiling window, pressing his fingertips flat against the cold glass beside his own faint reflection, exhaling visible mist as he stares at Earth's blue limb below (BG). Two paces back in the rib's shadow, Alien remains off-axis, refusing to step into the moonlight. Their movements are not synchronized."* |
| *"Medium two-shot on coastal cliff. Human says contact would destroy them. Alien listens silently."* | *"50mm OTS past Alien's mist-dampened shoulder (FG). Sea wind whips Ethan's open navy jacket collar across his neck; he braces both forearms on the wet steel guardrail, leaning slightly over the churning gray drop while squinting through salt spray as he speaks."* |
| *"Two-shot at desert telescope array. Alien explains the 1977 Wow! signal while Human reacts."* | *"Slow 35mm lateral tracking walk-and-talk. Alien strides calmly left-to-right across crunching desert gravel while giant white dish trusses sweep past foreground shadows. Half a step behind, Ethan hustles to match her pace, shielding his face from a cool gust carrying fine dust as he glances up at the looming steel dish."* |

---

## 2. 6-Input Playable Blocking & Core Scene Formula

Never write `"stands near the window"`. Fill all **6 blocking inputs**:
1. **Who moves**
2. **Start point**
3. **End point**
4. **Physical object touched / interacted with**
5. **Eyeline target**
6. **Bodily emotional signal** (jaw, knuckles, breath, weight shift)

**Core Scene Formula**:
```text
Scene = hero's desire + obstacle + space geometry + controlled gaze + editing rhythm
```
Missing *any one* turns the frame into decorative wallpaper.

**Three-Jobs Rule**: Every shot must **(a) change emotion**, **(b) advance physical action/info**, OR **(c) increase pressure**. Delete pure beauty filler.

---

## 3. Walter Murch Rule of Six & Fincher Camera Motivation

### Editing Priority (Walter Murch)
1. **Emotion (51%)** — honors inner truth of the moment.
2. **Story (23%)** — advances plot or reveals character.
3. **Rhythm (10%)** — lands on scene's musical beat.
4. **Eye-trace (7%)** — next shot catches viewer's gaze naturally.
5. **2D plane / axis (5%)** — preserves screen direction.
6. **3D space (4%)** — honors real location geometry.

*(Cutting purely for "fast pace" at #3 without #1 and #2 produces empty visual noise.)*

### Fincher Camera Motivation
Every camera move MUST answer **"what changed?"**:
- ❌ `"Cinematic gliding camera movement."`
- ✅ `"Push-in starts on 'I don't know' and stops cleanly when her jaw locks."`
- **Limit**: 1 dominant camera move per 5s shot (+ at most 1 subtle secondary texture like gentle breathing drift).
- **Spatial Clarity (Spielberg)**: Before fast sequences, state 1-sentence geography (*"Hero moves L→R, threat looms top-frame, barrier blocks right"*).

### B. Physical Camera Mechanics & Banned AI Moves (物理运镜铁律与 AI 翻车禁区)

**Strictly distinguish Dolly vs. Optical Zoom in every prompt**:
- **Dolly / Track (推轨 / 横移)**: The camera *body* moves physically through 3D space → creates **foreground/background parallax shift** (e.g., glass rib glides smoothly past foreground while actor deepens in frame). Use for spatial immersion, tension buildup, and world reveal.
- **Optical Zoom / Lens Push (光学变焦)**: The camera stays *planted*; focal length changes → **zero parallax**, compresses background flatly behind the subject's face. Use sparingly for sudden psychological dread or claustrophobic shock. Never write vague `"zoom in"` when you actually want a physical dolly push-in.

**Hard-Banned AI Collapse Camera Moves (明文禁止)**:
1. **`360°` Orbit / Full-Circle Wrap**: Melts faces, flips wardrobe/axis, and smears backgrounds — cap arcs strictly at **`15°–30°`**.
2. **High-Speed FPV Tracking Hero / Subject**: Destroys facial identity, hands, and 180° screen direction.
3. **Static Foreground Subject + Ultra-Fast Background Timelapse/Hyperlapse**: Instantly reads as cheap green-screen compositing and warps silhouette edges.
4. **`Static` / Locked Tripod Talking-Head** & **Adjacent Same-First-Frame Push-In**: Produces lifeless wallpaper shots and spring-bounce snap-back.

---

## 4. Kurosawa "Environment Plays" Pressure Palette

Pick **one environmental pressure** per scene and let it act *physically* on the actors:
- **Cold glass & condensation / reflection** → psychological quarantine, self-reckoning.
- **Damp sea mist & slick dark steel** → isolation, vulnerability, dread.
- **Desert wind, grit & sweeping dish shadow** → cosmic insignificance, impending truth.
- **Flickering overhead practical / sodium glow** → institutional trap, decay.
- **Airless hard-sun vacuum** → **ZERO wind, ZERO drifting dust, ZERO waving hair.**

---

## 5. Rhythm Ladder, Sound Arc & Five Anchors

- **Five Anchors (Commit before storyboarding)**: `1 main emotion · 1 visual motif · 1 anchor object · 1 break · 1 final image`.
- **Rhythm Ladder**: `long → shorter → shorter → PAUSE → impact` (the pause before impact hits harder than cut speed alone!).
- **Non-Progressive Test**: Compare Frame 1 vs. Last Frame (viewer-state + story-state). If unchanged → cut or rewrite.
- **Peak-End Rule**: Give the **Peak** the richest concrete physical detail + sharpest sound shift; design the **Final Image** deliberately (middle clips end on a *handoff*, never a fake climax).
- **Sound Arc Swap Test**: Every block names *(1) feeling, (2) diegetic vs. non-diegetic, (3) discrete SFX or named silence, (4) boundary contrast*. If you can swap adjacent blocks' sound notes unnoticed, rewrite them.

---

## 6. Anti-Slop I2V Prompting & Cross-Model Rules

1. **Camera FIRST** — put shot size, lens, and move in the opening words (first 30–40% of tokens).
2. **I2V Drift Shield** — when supplying `first_frame_image`, **do NOT re-describe static pixels** already visible (fights the reference & causes face drift). Describe **motion, physical consequence chains, light shift, micro-beats, and sound**.
3. **Three-Detail Rule** — audit every shot for **1 environmental pressure + 1 physical micro-action + 1 sound/motif anchor**. Ban empty boosters (`4K`, `hyperrealistic`, `cinematic`, `masterpiece`, `HDR glow`).
4. **Anti-Collapse 3-Module Skeleton (Complex / Multi-beat Shots)**:
   - `[Module 1 — References]`: Per-asset role binding + explicit exclusions (`"Use @Image 1 for appearance only; ignore its background"`).
   - `[Module 2 — Global Worldview & Specific Bans]`: Lens/light, real skin pores, 3 located imperfections, acting register, **specific collapse bans** (*"No mirrored arms, no wind in vacuum, no premature tears, no BGM, no extra dialogue"*).
   - `[Module 3 — Timestamped Beat]`: Physical directive + **emotional subtext** (*"Subtext: she isn't lecturing—she's testing if he already guessed"*).
5. **Priority Declaration (Overloaded Shots)**: Rank *(1) core subject that survives, (2) mandatory key shots, (3) freestyle transitions, (4) mandatory final frame*.
6. **Quick Model Syntax**:
   - **Muse Video 2**: 1 move + 3-mode voice tag + `NO background music, NO ambient score or synth pad, dry clean voice only.`
   - **Seedance 2.5**: `{dialogue}`, `<SFX>`, `(music)`, `【titles】`, `>=3s` windows, `"prohibit rigid cutting, prohibit objects appearing out of thin air"`.
   - **Kling 3.0**: Visual anchor before dialogue, inline tone, temporal bridges (`"Immediately,"`), positive phrasing in main prompt (avoid `"no X"` outside negative field).
   - **Veo 3.1**: `Says:` / `Audio:` / `SFX:`, `<=8s` spoken line budget, JSON schema to stop mood words bleeding into wardrobe colors.

---

## 7. 45–60 Shot Alternation Cadence & Bilingual Prompt Template

For a **~5-minute (`04:55–05:10`) US YouTube episode**, lock shot count to **`45–60` shots** (**average shot length `4–6s`** — never 150-cut 2s machine-gunning).

**Alternation Pattern**:
- Alternate **Grounded Character Anchor** (`OTS`, `Walk-and-Talk`, `CU`, `2–3s SILENT REACTION — MOUTH CLOSED`) ↔ **Pure Spectacle / Environment / Macro B-Roll** (`40%–50%` total runtime).
- **Zero** adjacent duplicate `Anchor ID`s (anti-spring-bounce snap-back) and **zero** mixed male/female speaking shots.

### Bilingual CN/EN Production Table Template (Seedance 2.5 / Kling 3.0 / Veo 3.1 / Muse Video 2)

| Shot | Time | Edit / Gen | Anchor ID | Type | Physical Move (Dolly vs Zoom) | Speaker | 中文导演意图（动作+环境压力+潜台词） | EN Generation Prompt (Camera-First + 3-Layer Depth + Voice Hygiene) |
| :--- | :--- | :---: | :--- | :---: | :--- | :--- | :--- | :--- |
| `S1-01` | `00:00.0–00:06.0` | `6.0s / 8s` | `ST1_OTS_ETHAN_NIGHT` | `OTS` | Slow **dolly** push-in (FG rib parallax) | `HUMAN (H1)` | 暗夜穹顶，过外星女虚化左肩；Ethan 手掌按住冰冷玻璃呼出微雾，压低声音试探确认。 | `50mm T2.0 ARRI Master Primes slow physical dolly push-in past blurred dark glass rib and Alien Woman's rear left shoulder (NO glowing elements on back, FG). Midground right, Human Man (Ethan lock, no glasses) presses fingertips flat against cold night glass, exhales faint mist beside his reflection, 8:1 cool moonlight, subtle 35mm grain, 24fps blur. Says: "<line>" [VOICE MODE: SPEAKING ON SCREEN] Clear lip-sync by Human Man ONLY. NO background music, NO ambient score or synth pad, dry clean dialogue voice only.` |

**Quick Model Syntax Adapters (swap tail/markers without rewriting blocking)**:
- **`Muse Video 2`**: Keep verbatim above (`[VOICE MODE: ...]` + dry suffix).
- **`Seedance 2.5`**: Wrap spoken text as `{<line>}`, SFX as `<subtle glass tap>`, music note as `(none — dry track)`, `>=3s` beat windows, add `"prohibit rigid cutting, prohibit objects appearing out of thin air"`.
- **`Kling 3.0`**: Keep visual anchor strictly before dialogue, place tone inline (`"low uneasy voice"`), use temporal bridges (`"Immediately,"`), move negative bans out of the main prompt.
- **`Veo 3.1`**: Format `Says: "<line>"`, `Audio: dry close-mic male voice, subtle deck hum`, `SFX: soft breath mist against glass`, `<=8s` spoken window.
