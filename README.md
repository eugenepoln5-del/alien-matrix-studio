# Alien Matrix Studio · 外星人×人类科幻对话矩阵全链路 Skill

一套**跨 Agent 平台可复用、实测验证**的科幻对话短视频/中长视频工业化生产 Skill（覆盖 YouTube 16:9 5 分钟成片 + 1080p 精剪 + TikTok 3:4/9:16 完整影院竖版发布包）。

兼容 **Antigravity、Claude Code、Codex、Cursor、OpenClaw** 等所有支持 `SKILL.md` 规范的 Agent 平台。

> **✨ v3.0 重大升级（彻底解决跨平台“没有电影感”）**
> - 新增独立导演核心手册 **`references/cinema-directing-bible.md`**：内置完整 NolanX 光学镜头词典（ARRI Master Primes / `35mm·50mm·85mm T1.8` / oval bokeh / halation / `35mm` 胶片颗粒 / `24fps` 动态模糊）、景别阶梯逻辑、`4:1 / 8:1+` 光比与空气介质、演员微表演节拍与 **6 点出镜前自检门禁**；
> - 升级 **`references/nolanx-prompt-playbook.md`**：废除一刀切直线推镜锁死，拆为 **3A 标准电影特写（`15°–25°` 微弧推镜/呼吸手持）** 与 **3B 细框眼镜/静态数字安全特写（直推 / `≤10°` 微漂）**，并新增 **2B 方案 B 双人实景沉浸穿越模板**；
> - 新增生图路由规范：优先自带 Nano Banana / `image-generator`，503/限流时降级 ToAPIs API，严禁人工 PIL 拼贴合成。

> **真实生产基准（IP 2 实测）**
> - **41 条合并母镜 + 3 条精准重拍（44 次生成，0 接口报错）**，总视频算力成本 **`$4.992`**（ToAPIs `muse-video-2` 720p）
> - 较 106 镜逐句直拍省 **30%+ 成本** 与 **61% 任务数**，100% 单说话人池实现 **0 跨性别串音**
> - 最终精剪产出 **106 镜无气口正反打（`5:09.5`、`1920×1080 @ 24fps`）**，混音峰值 `-4.5 dB`、人声领先配乐 `15.8–19.6 dB`、132 条单行大片英文字幕、`307.98s` 精准切纯黑 `#000000`

---

## 快速安装

### 方式 1：Skills CLI 一键安装
```bash
npx skills add eugenepoln5-del/alien-matrix-studio
```

### 方式 2：克隆到全局 Skills 目录
```bash
git clone https://github.com/eugenepoln5-del/alien-matrix-studio.git ~/.agents/skills/alien-matrix-studio
```

---

## 6 阶段工业化管线

| 阶段 | 核心动作 | 关键产出 / 脚本 |
| :--- | :--- | :--- |
| **0. 矩阵隔离与圣经** | 一集一新对话、一号一目录，锁定双主角英文词与 180° 轴线 | `references/bible-template.md` |
| **1. 关键帧预检** | 只读子代理逐帧排查服化微差（锁紧胸上景）、HUD 乱码禁区、首尾帧对齐对 | 关键帧防穿帮清单 |
| **2. NolanX 6 点门禁 + 单人池** | 光学镜头/景别阶梯/光比/分级运镜/微表演、方案 B 实景穿越、单说话人合并母镜、**禁 BGM 干声后缀**、**静态时钟锁字**、首尾帧延时 morph | `references/cinema-directing-bible.md`<br>`references/nolanx-prompt-playbook.md` |
| **3. 4 条试拍门禁 → 并发放量** | 先验开场 / 延时神镜 / 9s 情绪核 / 结局，通过后并发提交并落盘台账防丢单 | `toapis_tracker.json` |
| **4. 声学 + 接触表双质检** | 自动抓 `24kHz` 低码率异常、`F0/F3` 性别与共振峰核查、底噪干声与尾字余量、逐秒接触表 | `scripts/audit_audio_and_sheets.py` |
| **5. Whisper DP 精剪 → ChatCut** | 词级时间戳单调 DP 对齐、原稿校正防同音词、`<=52` 字符字幕、免费深空配乐 `-7 dB` 平滑闪避、1080p 导出 + 首中尾质检 | `scripts/extract_whisper_timestamps.py`<br>`scripts/build_cut_plan.py`<br>`references/chatcut-and-distribution.md` |
| **6. 高 CTR 封面与竖版包** | YouTube 16:9（**右下角绝对留空**避开时长标）、TikTok 3:4 2K（置顶居中安全区）、完整 9:16 影院竖版（安全 `textfile=` 渲染） | `scripts/render_tiktok_vertical.sh` |

---

## 内置脚本说明（零私密路径，开箱即用）

### 1. 客观声学审计 + 接触表生成（`ffmpeg` + `numpy`）
```bash
python3 scripts/audit_audio_and_sheets.py \
  --videos-dir ./videos \
  --out-dir ./qa_sheets \
  --fps 1
```
自动检查异常采样率（如掉至 `24kHz`）、异常体积、F0 基频中位数、静默段底噪（验证禁 BGM 是否生效）、尾字余量，并生成紧凑型 JPEG 接触表供只读子代理目视验货。

### 2. Faster-Whisper 词级时间戳提取
```bash
python3 scripts/extract_whisper_timestamps.py \
  --videos-dir ./videos \
  --out ./transcripts.json \
  --model small.en
```

### 3. 单调 DP 无气口精剪计划 + 原稿校对 SRT 生成
```bash
# 查看 mapping JSON 格式示例
python3 scripts/build_cut_plan.py --sample-mapping

# 生成剪辑计划与 <=52 字符英文字幕
python3 scripts/build_cut_plan.py \
  --script ./script.md \
  --mapping ./line_to_clip_map.json \
  --transcripts ./transcripts.json \
  --out-plan ./chatcut_cut_plan.json \
  --out-srt ./episode_en.srt \
  --fps 24 --max-chars 52 --black-seconds 1.5
```

### 4. TikTok 完整横转竖影院版（1080×1920，撇号安全）
```bash
bash scripts/render_tiktok_vertical.sh \
  ./episode_1080p.mp4 \
  ./episode_tiktok_9x16.mp4 \
  "CITIES BEFORE US?" \
  "EARTH ERASED THEM"
```
内置 `textfile=` + `expansion=none`，彻底消除 FFmpeg `drawtext` 未转义撇号报错。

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
    └── render_tiktok_vertical.sh
```

## 依赖说明
- `ffmpeg` / `ffprobe`（用于声学审计、接触表、切片与竖版压制）
- `python3`（`numpy` 用于声学指标；`faster-whisper` 用于词级时间戳）
- 可选 MCP：ToAPIs（视频/图片生成）、ChatCut Desktop（可视化二次微调精剪与免费科幻配乐库）

## License
MIT License
