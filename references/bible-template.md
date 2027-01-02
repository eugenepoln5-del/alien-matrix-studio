# Universe Bible Template (`BIBLE.md`)

> Copy this template into your local matrix root (`00_shared/BIBLE.md`). Keep one source of truth across episodes and conversations. **Never commit private API keys or personal workspace paths to public repos.**

---

## 1. Account & IP Registry

| IP / Folder | Channel / Handle | Cast & Exclusive Stage | 180° Axis | Status |
| :--- | :--- | :--- | :--- | :--- |
| **IP 1** (`ip1_series/`) | YouTube: `<Channel Name>` | `<Alien Name>` + `<Human Name>` / `<Stage>` | Alien Left `→` / Human Right `←` | Active |
| **IP 2** (`ip2_series/`) | YouTube: `<Channel Name>` | `<Alien Name>` + `<Human Name>` / `<Stage>` | Alien Left `→` / Human Right `←` (unified across matrix) | Active |
| **TikTok Matrix** (`tiktok/`) | `@<handle>` | Reuses full 16:9 masters as **full 9:16 cinema vertical** | Matches source IP | Active |

---

## 2. Character Lock Phrases (Verbatim English, Required in Every Prompt)

### IP 1 — Alien Lead (`Left →` or `Right ←`)
- **Appearance anchor**: `<skin tone, eyes, ear shape, jewelry/no jewelry, hair color & braid/clasp position, forehead clean/marked, suit material/color/trim/core (front chest ONLY; NO glowing elements, lights, or core on back)>`
- **Voice lock**: `clear calm cool young woman's voice (NEVER male voice)`

### IP 1 — Human Lead (`Right ←` or `Left →`)
- **Appearance anchor**: `<age range, hair, facial hair, glasses style, jacket cut/pockets/zipper, inner shirt, trousers, watch>`
- **Voice lock**: `clear natural American male voice`

> **Quarantine rule**: Prefix any superseded or off-axis image with `_RETIRED_` and move it out of active keyframe manifests so it is never uploaded or passed to generation models.

---

## 3. Published Episode Benchmarks

| Episode | Title | Length | Theme | CTR | Retention (AVD) | Key Lesson |
| :--- | :--- | :---: | :--- | :---: | :---: | :--- |
| EP01 | `<Title>` | `5:12` | `<Topic>` | `—` | `—` | Avoid black-void opening |
| EP02 | `<Title>` | `4:58` | `<Topic>` | `—` | `—` | Unified dome stage + bottom-right empty cover |

---

## 4. Reusable Uploaded Media Library

Record public HTTPS URLs returned by your image upload step so all shots and covers reuse them without redundant uploads:

| Local File | Description / Checksum Note | Public HTTPS URL |
| :--- | :--- | :--- |
| `assets/alien_closeup.jpg` | Facing `<left/right>`, wardrobe verified | `<https://...>` |
| `assets/human_closeup.jpg` | Facing `<left/right>`, wardrobe verified | `<https://...>` |
| `keyframes/01_hook.jpg` | Unified opening stage two-shot | `<https://...>` |

---

## 5. New Episode Kickoff Prompt

```text
Using alien-matrix-studio, read BIBLE.md and <episode>/script.md.
Using only approved keyframes in <episode>/ (ignore _RETIRED_*), output:
1. NolanX single-speaker pooled master shot list (4-clip pilot gate marked)
2. Full verbatim prompts with dry-voice / no-BGM suffix & text-lock guards
3. Cost estimate at current model per-second pricing
```
