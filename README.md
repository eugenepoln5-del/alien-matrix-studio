# Alien Matrix Studio · 外星人×人类科幻对话矩阵全链路 Skill（v3.5）

一套**跨 Agent 平台可复用、经四集实看复盘迭代**的科幻对话中长视频工业化生产 Skill（覆盖 YouTube 16:9 5 分钟 1080p 精剪成片 + TikTok 3:4/9:16 完整影院竖版发布包）。

兼容 **Antigravity、Claude Code、Codex、Cursor、OpenClaw** 等所有支持 `SKILL.md` 规范的 Agent 平台。

> **✨ v3.5 重大升级（2026-12-31 四集实看复盘固化）**
> 彻底修复旧流水线中“大头贴站桩、弹簧倒带、人物瞬移、0 秒硬切漏字、中途换声优、720p 裸导、配乐错配、音量发虚”等 8 大问题：
> - **视觉资产硬配比**：每集纯奇观/环境/微距 B-Roll 占比 **`40%–50%`**，核心场景配齐 **空景三角度（正打 / 反打几何翻转 / 大全景）+ 同光线 OTS 过肩镜 + `2–3s` 静音反应镜头池**；
> - **4 本连续性台账 & 8 点导演门禁**：场景光影、服装/眼镜/道具、站坐/180°轴线、情绪/伏笔回收四账锁定；剪辑镜头（`1.5–4.5s`）与生成素材段（`6–10s` 含 `0.5–1s` 余量）解耦；
> - **反弹簧倒带 & 3 态人声标记**：严禁同首帧在相邻镜头反复起跑慢推；显式标注 `SPEAKING` / `SILENT REACTION (MOUTH CLOSED)` / `VOICEOVER`；
> - **3 级穿帮止损 & F0 防换声优**：能剪就剪 → 截帧修图补 → 最后重抽（单镜 2 次失败即换机位）；同一角色跨母镜基频漂移 `>15 Hz` 硬拦截；
> - **原生 1080p + 4 轨声音 + `-14 LUFS` 母带**：ChatCut 时间线直接建 `1920×1080 @ 24fps`，对白 + 连续环境铺底（Room Tone）+ SFX + 按情绪分段 BGM，恢复双色关键词高亮字幕（不提前剧透）；
> - **新增 `scripts/master_finishing.py`**：一体化扫描隐形黑边、`>=1.8s` 极暗/纯黑帧、响度与真峰值；内置 **`25ms` 平滑淡入淡出**的高潮前真空静音（无硬切爆音）+ 两遍线性 **`-14 LUFS / -1.5 dBTP`** 无损母带；
> - **明确排除项**：禁用 `1.5s` 静态海报片头（保 YouTube 0–3s 留存）、禁用竖屏爽剧套路、禁用“对白绝对固定机位”。

---

## 快速安装 / 更新

### 方式 1：Skills CLI 一键安装
```bash
npx skills add eugenepoln5-del/alien-matrix-studio
```

### 方式 2：克隆或拉取更新（另一台电脑同步 v3.5）
```bash
# 首次安装
git clone https://github.com/eugenepoln5-del/alien-matrix-studio.git ~/.agents/skills/alien-matrix-studio

# 已有仓库更新到 v3.5
git -C ~/.agents/skills/alien-matrix-studio pull --rebase origin main
```

---

## 7 阶段工业化管线（v3.5）

| 阶段 | 核心动作 | 关键产出 / 脚本 |
| :--- | :--- | :--- |
| **0. 矩阵隔离与圣经** | 一集一新对话、一号一目录，锁定双主角英文词、180° 轴线与生图路由规则 | `references/bible-template.md` |
| **1. 剧本去水与 4 本台账** | 删 30% 无意义 1 秒捧哏、但是/因此因果链、3 拍母题、0–3s 奇观开场、4 本台账 + 三帽自检 | `references/cinema-directing-bible.md` |
| **2. 场景套包与关键帧预检** | `40%–50%` 纯 B-Roll、空景三角度（含反打翻转）、同光线 OTS、静音反应镜池、`#2B2D30` 道具三视图 | 关键帧防穿帮清单 |
| **3. 8 点门禁 + 3 态人声** | 光学镜头/尺度锚点(`<=12%`)/光比/一镜一动作一单调运镜/微表演/反倒带/3 态人声+禁 BGM 后缀 | `references/nolanx-prompt-playbook.md` |
| **4. 4 条试拍门禁 → 并发放量** | 先验奇观开场 / 延时神镜 / OTS 或情绪特写 / 结局，通过后并发提交并落盘台账防丢单 | `toapis_tracker.json` |
| **5. 声学 + 视觉质检与止损** | 抓异常采样率、**`F0` 跨镜漂移 `>15 Hz` 防换人**、3 级止损 + 2 次失败原则 | `scripts/audit_audio_and_sheets.py` |
| **6. 1080p ChatCut 4 轨精剪 + 母带** | `1920×1080 @ 24fps`、禁 `0.00s` 硬切、4 轨声音、双色高亮字幕、**`-14 LUFS / -1.5 dBTP`** + 黑边/极暗帧体检 | `scripts/extract_whisper_timestamps.py`<br>`scripts/build_cut_plan.py`<br>`scripts/master_finishing.py`<br>`references/chatcut-and-distribution.md` |
| **7. 高 CTR 封面与竖版包** | YouTube 16:9（右下角留空）、TikTok 3:4 2K、完整 9:16 影院竖版（不做 65s 精华） | `scripts/render_tiktok_vertical.sh` |

---

## 内置脚本说明（零私密路径，兼容 Python 3.9+）

### 1. 黑边 / 极暗帧 / 响度体检 + `-14 LUFS` 线性母带（v3.5 新增）
```bash
# 只读体检：检测隐形黑边、>=1.8s 极暗/纯黑画面（跳过末尾 2.5s 黑卡）、LUFS 与真峰值
python3 scripts/master_finishing.py \
  --input ./episode_1080p.mp4 \
  --audit-only \
  --report-path ./audit.json

# 无损视频直出（-c:v copy）+ 两遍线性 -14 LUFS / -1.5 dBTP + 可选 25ms 平滑高潮前真空静音
python3 scripts/master_finishing.py \
  --input ./episode_1080p.mp4 \
  --output ./episode_1080p_mastered.mp4 \
  --vacuum-start 228.5 --vacuum-dur 1.3

# 可选：自动裁隐形黑边 + 1080p + 统一微颗粒 + 显式 BT.709 色彩标签
python3 scripts/master_finishing.py \
  --input ./episode_1080p.mp4 \
  --output ./episode_1080p_graded.mp4 \
  --grade neutral-cinema --target-width 1920 --target-height 1080
```

### 2. 客观声学审计 + 接触表生成（`ffmpeg` + `numpy`）
```bash
python3 scripts/audit_audio_and_sheets.py \
  --videos-dir ./videos \
  --out-dir ./qa_sheets \
  --fps 1
```

### 3. Faster-Whisper 词级时间戳提取
```bash
python3 scripts/extract_whisper_timestamps.py \
  --videos-dir ./videos \
  --out ./transcripts.json \
  --model small.en
```

### 4. 单调 DP 精剪计划 + 原稿校对 SRT 生成
```bash
python3 scripts/build_cut_plan.py \
  --script ./script.md \
  --mapping ./line_to_clip_map.json \
  --transcripts ./transcripts.json \
  --out-plan ./chatcut_cut_plan.json \
  --out-srt ./episode_en.srt \
  --fps 24 --max-chars 52 --black-seconds 1.5
```

### 5. TikTok 完整横转竖影院版（1080×1920，撇号安全）
```bash
bash scripts/render_tiktok_vertical.sh \
  ./episode_1080p_mastered.mp4 \
  ./episode_tiktok_9x16.mp4 \
  "CITIES BEFORE US?" \
  "EARTH ERASED THEM"
```

---

## 目录结构

```text
alien-matrix-studio/
├── LICENSE
├── README.md
├── SKILL.md
├── references/
│   ├── bible-template.md
│   ├── cinema-directing-bible.md
│   ├── nolanx-prompt-playbook.md
│   └── chatcut-and-distribution.md
└── scripts/
    ├── audit_audio_and_sheets.py
    ├── build_cut_plan.py
    ├── extract_whisper_timestamps.py
    ├── master_finishing.py
    └── render_tiktok_vertical.sh
```

## 依赖说明
- `ffmpeg` / `ffprobe`
- `python3`（3.9+；`master_finishing.py` 纯标准库无第三方依赖；`numpy` 用于声学审计；`faster-whisper` 用于词级时间戳）
- 可选 MCP：ToAPIs（视频/图片生成）、ChatCut Desktop（可视化二次微调精剪与免费科幻配乐库）

## License
MIT License
