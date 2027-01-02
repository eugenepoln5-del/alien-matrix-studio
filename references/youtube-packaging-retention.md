# US YouTube Packaging, Hook Scoring & Retention Reference

> Adapted under MIT License from `Jakeschincariol/youtube-agent-skill` (`Copyright (c) 2026 Jake Schincariol`).

---

## 1. The 15-Second Hook Law (3 Mandatory Jobs)

Every US YouTube opening (`0:00–0:15`) must do all three jobs or viewers leak immediately:
1. **Confirm the click** promised by Title + Thumbnail in **Sentence 1** (ignoring the title triggers the **`0:08` drop**).
2. **Open one question** the viewer cannot close on their own.
3. **Prove the payoff exists** inside the first `20s` (doing *only* #3 turns the hook into a spoiler/summary and leaks).

**Five Hard Rules**:
- Confirm the title in Sentence 1.
- **One idea only** — two promises keep neither.
- **Specific beats big** — numbers, dates, and proper nouns outperform adjectives.
- **Show the promised artifact inside `20s`**.
- **Never** open with `"Hey guys"`, channel branding, or a subscribe pitch (the #1 cause of the `0:30` cliff).

---

## 2. Best 11 Hook Formulas for Sci-Fi, Documentary & Dialogue Storytelling

*(Filtered for living-room TV & mature US YouTube audiences — avoiding clicky creator/SaaS gimmicks.)*

| Formula ID | Pattern | Best Use | Trap to Avoid |
| :--- | :--- | :--- | :--- |
| `contrarian-flip` | State the accepted belief, then invert it (*"Everyone thinks X... is backwards."*) | Space myths, Fermi Paradox | Must show proof inside next `15s` |
| `the-impossible` | Paradox / impossibility (*"without"*, *"never"*, *"zero"*) | Aliens ignoring Earth, Mars clues | Feels clickbait if proof waits past `20s` |
| `the-statistic` | Flat, surprising number + immediate consequence | Cosmic scale, extinction math | Must be verifiable & sourced |
| `the-insider` | Hidden or buried system truth (*"hidden"*, *"buried"*, *"nobody notices"*) | Quarantine / cover-up themes | Avoid vague conspiracy fluff |
| `the-warning` | Real stakes / cost (*"Before you..."*, *"Stop..."*, *"Do not..."*) | Great Filter, Dark Forest | Don't cry wolf |
| `the-question` | Direct burning question (*"Why / How / What...?"*) | Opening mid-conflict dialogue | Don't answer it in the next sentence |
| `the-reveal` | Promise a concrete visual artifact, show it early | 1977 printout, 'Oumuamua, relic | Delaying reveal past `1:00` causes a cliff |
| `the-before-after` | Two stark states across one hard cut | 1903 → 1969, Night → Dawn | Needs real visual contrast (not talking-head) |
| `the-origin` | Where the mystery really started (*"The real reason..."*) | Origin lore, scientific papers | Skip slow textbook preamble |
| `the-mistake` | Expose a blind spot the viewer holds | Human assumption reversals | Don't lecture condescendingly |
| `the-comparison` | Two named scenarios, one decisive winner/loser | Nursery vs. Prison, Zoo vs. Forest | Must commit to the stake |

---

## 3. Exact 5-Property Weakest-Link Hook Rubric (`hookscore`)

Calibrated for 15-second openings (9–24 words ≈ 4–10s spoken). **Verdict rule**:
```text
verdict = round(0.60 * mean(5 properties) + 0.40 * min(5 properties))
```
*Why 40% weakest-link?* Four 100s plus one dead property still leaks viewers at the dead property.
- **Bands**: `>= 72` **STRONG** | `55–71` **WORKABLE** | `< 55` **WEAK**

| Property | Scoring Formula (clamped `0–100`) |
| :--- | :--- |
| **`SPECIFICITY`** | `34 + 22 * count(numbers/time units) + min(18, 6 * mid-sentence proper nouns) - 16 * vague_words - 5 * filler_words` |
| **`ADDRESS`** | `26 + 20 * count(you/your/you're/yourself) + (30 if you/your in first 6 words else 0)` |
| **`STAKES`** | `22 + 26 * count(lose, lost, waste, quit, fail, cost, risk, before, stop, never, die, dying, dead, trap, destroy, vanish, kill, warn) + (14 if number present else 0)` |
| **`CURIOSITY`** | `24 + 17 * count(why, how, what, which, until, before, but, nobody, almost, except, reason, not, never) + (18 if ends with "?" else 0) - (18 if self-resolving "because/so that/which means")` |
| **`BREVITY`** | `9–24 words = 100`. Under `9`: `max(30, 100 - (9 - n) * 11)`. Over `24`: `max(10, 100 - (n - 24) * 7)`. |

*Note for in-universe sci-fi dialogue*: Pure 3rd-person drama lines occasionally omit `"you/your"` in the first 6 words; prioritize keeping **`SPECIFICITY`, `STAKES`, `CURIOSITY`, and `BREVITY` >= 70** (or direct-address humanity as `"you"` through the alien speaker, which naturally boosts `ADDRESS` too!).

**Workflow**: Draft **5 hooks** across distinct formulas → score all 5 → surface **top 2** with weakest-link rewrite notes.

---

## 4. Paired Title–Thumbnail Linting Rules (`title.py`)

Write and lint Title + Thumbnail **as one single click surface**:

1. **Zero Duplicate Content Words**: Any shared non-stopword between Title and Thumbnail fails (`EARTH IS QUARANTINED` + `...Why Earth Is Inside a Galactic Quarantine Zone` wastes half the click surface!). Say *different words for the same promise*.
2. **Thumbnail Text Ceiling**: **`<=3` words maximum** (at feed size, word #4 smears into grey). Always specify the 4-part brief: *expression, framing, `<=3` words, background contrast at feed size* (+ keep YouTube bottom-right corner dark and empty).
3. **Truncation & Subject Survival**:
   - Desktop search cut: **`<=60` chars**
   - Mobile home feed cut: **`<=40` chars** — make sure the core subject survives inside the first 40 characters!
4. **Front-Load Subject**: Include at least one content word in the first **3 words**.
5. **Concrete Anchor**: Include a **number, proper noun, or date** (single most reliable CTR lift).
6. **Ban Vague Hype**: `amazing, incredible, insane, crazy, huge, massive, ultimate, best, powerful, secret, revolutionary, mindblowing, epic, perfect, complete, everything`.
7. **ALL-CAPS Ceiling**: **1–2** caps words = emphasis bonus; **`>2`** = spam flag.
8. **Score Formula**: `clamp(0..100, 100 - 14 * len(issues) + 4 * len(good))`.

**Workflow**: Draft **10 titles** → lint all 10 → pick **top 3** → pair the winner with a non-duplicating `<=3`-word thumbnail brief.

---

## 5. Retention Curve Triage & Edit Discipline

| Failure Mode | Threshold | Root Cause & Fix |
| :--- | :--- | :--- |
| **`HOOK LEAK`** (`0:00–0:30`) | `<25%` drop healthy · `25–39.9%` leaking · `>=40%` severe | **Fix first, always in the first 15s of script — NEVER in the edit.** |
| **`CLIFFS`** | Single drop **`>0.8%`** (top 5 by slope) | Un-signposted topic shift, slow setup, or sponsor read. Check ±4s transcript. |
| **`SLIDE`** | Steady bleed across middle after `0:30` | Pacing problem, not topic. **Cut the middle**, don't rewrite it. |

- **Body Beat Rhythm**: One idea per beat (`~150 wpm`), every beat carries an explicit `[ON SCREEN: ...]` visual cue (*"a talking head with nothing to look at is a podcast"*).
- **Breath-Preserving Tightening (`deadair.py`)**: Flag pauses over **`0.45s`** (tight: `0.35s`) and trim **from the middle** (`prev_end + floor/2` to `next_start - floor/2`) so both sides keep natural breath — never cut flush against consonants.
- **Single-Ask Ending**: Verbally/visually deliver the promised payoff, then close with **ONE ask — never three** (multi-CTA endings trigger steep exit cliffs).
