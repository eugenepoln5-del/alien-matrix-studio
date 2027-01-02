# Alien Matrix Studio · 外星人×人类科幻对话矩阵全链路 Skill（v4.0 完整融合版）

一套**跨 Agent 平台可复用、经真实美区 YouTube 数据与四集复盘锤炼**的科幻对话电影级工业化生产 Skill（覆盖美区客厅大电视 16:9 1080p/4K 精剪成片 + TikTok 3:4/9:16 完整影院竖版发布包）。

兼容 **Antigravity、Claude Code、Codex、Cursor、OpenClaw** 等所有支持 `SKILL.md` 规范的 Agent 平台。

---

## ✨ v4.0 重大合并升级（整合 v3.5 工业管线 + v2.0 美区电影导演与排雷体系）

1. **三号人设与 180° 轴线彻底统一**：`Look Up Human`（IP 1）/ `Not First Human`（IP 2）/ `Quiet Now Human`（IP 3）统一锁定 **外星居左朝右 `→` ｜ 人类居右朝左 `←`**、**外星人背部严禁任何发光件**、**35mm 胶片实拍感**、**画面零文字乱码**（IP 3 声线性别反转显式锁死）。
2. **反绿幕站桩 5 条物理落地定律**：终结“大头贴贴纸站桩”，要求每个人物镜至少具备 2 项真实物理锚点（触碰实物/道具、6 要素有动机走位、环境反向作用于人、三层前景遮挡纵深、欲望权力调度 + 破双胞胎同步）。
3. **美区爆款编剧与留存数学**：融合 Title+Thumbnail 零重复体检（`<=60` 桌面 / `<=40` 手机 / `<=3` 封面词 / 右下角留空）、11 大科幻钩子公式与木桶打分法（`0.60×均分+0.40×最低项`）、Truby 5 分钟 7 步骨架、双人对话变三方博弈（Trialogue），以及**美剧化短对白**（单句 6–22 词常规 / 硬顶 35 词、去翻译腔、删 30% 废话捧哏）。
4. **物理运镜铁律与 AI 翻车禁区**：严格区分**推轨（Dolly，有空间视差） vs 光学变焦（Zoom，无视差压缩）**；明文禁用 **`360°` 环绕**（弧度封顶 `15°–30°`）、**带主角高速 FPV**、**前景静止+背景超高速延时**、**死机位**、**相邻同首帧倒带**；锁定 **45–60 镜（均镜 4–6s）** + **`40%–50%` 纯 B-Roll**，直接输出适配 **Seedance 2.5 / Kling 3.0 / Veo 3.1 / Muse Video 2** 的 10 列中英双语提示词表。
5. **新增 9 维开拍前自动排雷脚本 `scripts/audit_cinema_script.py`**：零付费提前拦截标题封面重复、弱钩子、贴纸感站桩镜、IP 串号、外星背发光、文字乱码、单帧过载、物理/时代穿帮、YouTube 黄标限流词、禁区运镜/倒带/混声、超 35 词独白与翻译腔（智能识别否定词与台词引号，零误报）。
6. **三级零浪费生图路由（已实测跑通）**：`自带 Nano Banana 优先` → **`本机 codex CLI（ChatGPT 会员内置生图，零额外 API 费，空景/B-Roll/封面排版强项）`** → `ToAPIs gemini-nano-banana-3 付费兜底` → 严禁 PIL/FFmpeg 拼贴合成。
7. **完整保留 v3.5 后期与母带家底**：4 本连续性台账、空景三角度、静音反应镜池、`F0 <=15 Hz` 防换声优、3 级穿帮止损、ChatCut 原生 1080p/4K 四轨声音 + 双色高亮字幕、`25ms` 平滑真空静音 + **`-14 LUFS / -1.5 dBTP`** 线性母带、完整 9:16 TikTok 竖版包（不做 65s 精华）与发布后留存曲线三类诊断。

---

## 快速安装 / 另一台电脑同步更新

### 方式 1：Skills CLI 一键安装
```bash
npx skills add eugenepoln5-del/alien-matrix-studio
```

### 方式 2：克隆或拉取更新到 v4.0
```bash
# 首次安装
git clone https://github.com/eugenepoln5-del/alien-matrix-studio.git ~/.agents/skills/alien-matrix-studio

# 已有仓库更新到 v4.0（另一台电脑 Codex 同步）
git -C ~/.agents/skills/alien-matrix-studio pull --rebase origin main
```

*(如 Codex 读取 `~/.codex/skills/alien-matrix-studio`，建一次软链即可长期同步：`ln -sfn ~/.agents/skills/alien-matrix-studio ~/.codex/skills/alien-matrix-studio`)*

---

## 8 阶段工业化管线（v4.0）

| 阶段 | 核心动作 | 关键产出 / 脚本 |
| :--- | :--- | :--- |
| **0. 隔离、三号统一锁与三级生图** | `Look Up Human` / `Not First Human` / `Quiet Now Human` 统一外星左/人类右与背无发光；Nano Banana → `codex` CLI ChatGPT → ToAPIs | `references/ip-visual-locks.md`<br>`references/bible-template.md` |
| **1. 包装、钩子与美剧短对白** | 标题封面零重复、5 钩子木桶打分、`0–3s` 兑现封面、Truby 7 步骨架、Trialogue、去翻译腔、`<=35` 词上限 | `references/youtube-packaging-retention.md`<br>`references/hollywood-screenwriting-craft.md` |
| **2. 4 本台账与场景资产套包** | 四本连续性台账、`40%–50%` 纯 B-Roll、空景三角度（`<=12%` 尺度锚）、OTS `>=10`、静音反应镜池 `>=4` | `references/cinema-directing-bible.md` |
| **3. 反绿幕调度、物理运镜与双语表** | 5 条物理落地定律、推轨 vs 变焦、禁区运镜、45–60 镜（均镜 4–6s）、3 态人声、中英适配 Seedance/Kling/Veo/Muse | `references/anti-greenscreen-blocking-directing.md`<br>`references/nolanx-prompt-playbook.md` |
| **4. 9 维开拍前自动排雷** | **花钱前必跑**：标题封面/钩子/贴纸感/串号/背发光/乱码/过载/穿帮/黄标/禁区运镜/倒带/混声/长独白 | `scripts/audit_cinema_script.py` |
| **5. 4 条试拍 → 并发放量与质检** | 试拍门禁、台账防丢单、`F0 <=15 Hz` 防换声优、3 级止损 + 2 次失败即改机位 | `scripts/audit_audio_and_sheets.py` |
| **6. 1080p/4K 4 轨精剪与母带** | 原生 1080p/4K 24fps、禁 `0.00s` 硬切、4 轨声音 + `25ms` 真空静音、双色高亮字幕、`-14 LUFS / -1.5 dBTP` | `scripts/extract_whisper_timestamps.py`<br>`scripts/build_cut_plan.py`<br>`scripts/master_finishing.py`<br>`references/us-tv-production-post-mastering.md`<br>`references/chatcut-and-distribution.md` |
| **7. 封面、TikTok 完整竖版与复盘** | 16:9 右下角留空、1 秒二选一置顶投票、完整 9:16 竖版（禁 65s 精华）、留存曲线三类诊断 | `scripts/render_tiktok_vertical.sh` |

---

## 内置脚本速查（零私密路径，兼容 Python 3.9+）

### 1. 9 维开拍前排雷自检（v4.0 核心新增）
```bash
python3 scripts/audit_cinema_script.py \
  --ip ip1 \
  --title "An Alien Explains Why Space Around Earth Is Sealed Off" \
  --thumb "QUARANTINE ZONE" \
  --hook "You are not alone among 200 billion stars. Your world is locked in quarantine—and nobody will warn you why." \
  --storyboard ./storyboard.md \
  --script ./script_lines.txt
```
*(支持 `--ip ip1|ip2|ip3` 及频道别名 `lookuphuman`/`notfirsthuman`/`quietnowhuman`，支持 `--json` 输出。)*

### 2. 黑边 / 极暗帧 / 响度体检 + `-14 LUFS` 线性母带
```bash
python3 scripts/master_finishing.py --input ./episode_1080p.mp4 --audit-only --report-path ./audit.json
python3 scripts/master_finishing.py \
  --input ./episode_1080p.mp4 --output ./episode_1080p_mastered.mp4 \
  --vacuum-start 271.0 --vacuum-dur 1.2
```

### 3. 客观声学 `F0` 审计与接触表
```bash
python3 scripts/audit_audio_and_sheets.py --videos-dir ./videos --out-dir ./qa_sheets --fps 1
```

### 4. Faster-Whisper 词级时间戳 & DP 精剪计划 / SRT
```bash
python3 scripts/extract_whisper_timestamps.py --videos-dir ./videos --out ./transcripts.json --model small.en
python3 scripts/build_cut_plan.py \
  --script ./script.md --mapping ./line_to_clip_map.json --transcripts ./transcripts.json \
  --out-plan ./chatcut_cut_plan.json --out-srt ./episode_en.srt \
  --fps 24 --max-chars 52 --black-seconds 1.5
```

### 5. TikTok 完整横转竖影院版（1080×1920，撇号安全）
```bash
bash scripts/render_tiktok_vertical.sh \
  ./episode_1080p_mastered.mp4 \
  ./episode_tiktok_9x16.mp4 \
  "QUARANTINE ZONE" \
  "WHY SPACE IS SILENT"
```

---

## 目录结构

```text
alien-matrix-studio/
├── LICENSE
├── NOTICE.md
├── README.md
├── SKILL.md
├── references/
│   ├── anti-greenscreen-blocking-directing.md
│   ├── bible-template.md
│   ├── chatcut-and-distribution.md
│   ├── cinema-directing-bible.md
│   ├── hollywood-screenwriting-craft.md
│   ├── ip-visual-locks.md
│   ├── nolanx-prompt-playbook.md
│   ├── us-tv-production-post-mastering.md
│   └── youtube-packaging-retention.md
└── scripts/
    ├── audit_audio_and_sheets.py
    ├── audit_cinema_script.py
    ├── build_cut_plan.py
    ├── extract_whisper_timestamps.py
    ├── master_finishing.py
    └── render_tiktok_vertical.sh
```

## 依赖与开源署名
- `ffmpeg` / `ffprobe` · `python3`（3.9+；`audit_cinema_script.py` 与 `master_finishing.py` 纯标准库无第三方依赖）
- 可选：`numpy`（声学审计）、`faster-whisper`（词级时间戳）、`codex` CLI（ChatGPT 会员零成本生图）、ToAPIs MCP、ChatCut Desktop
- License: **MIT License** · 部分编剧/导演/YouTube 方法论改编自 `smixs/visual-skills`（CC BY 4.0）、`jtydhr88/screenwriting-skills`（MIT）、`Jakeschincariol/youtube-agent-skill`（MIT），完整署名见 [NOTICE.md](NOTICE.md)。
