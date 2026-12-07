# tools/ — 共享工具索引

> **别和 `本地工具/` 搞混**：本目录 `tools/` 在 git 里，只放这张**索引**（工具在哪）；`本地工具/` 被 gitignore，放的是**实体**（73 MB 的程序、模型、个人主页）。一个是地图，一个是仓库。

本目录**不放工具实体**。工具实体留在各自项目里，这里只记「哪个工具在哪、怎么用、是否还活着」，给从 Home Repo 启动的 Agent 一张清单。

工具的详细环境与版本见技能 `local-env-toolchain`（`~/HomeRepo/skills/local-env-toolchain/references/`）。若本文与旧文档冲突，以本文为准。

## 跨项目可用

| 用途 | 命令 / 路径 | 备注 |
|---|---|---|
| 文字识别 OCR | `vision-ocr <图片\|PDF> [--json]` | Apple Vision，中英日韩；入口 `~/.local/bin/vision-ocr`；禁 Tesseract |
| 配音 | `python3 ~/Coding/视频/工具/配音.py <文本\|稿子> -o out.wav` | 本地 Qwen3-TTS，克隆+情感；细节见 `视频/工具/README-语音.md` |
| 转写 / 字幕时间轴 | `python3 ~/Coding/视频/工具/转写.py out.wav -o out.json` | 本地 Qwen3-ASR |
| Office 转换 | `lo pdf\|png\|text <文档>` | LibreOffice 封装；`lo doctor` 自检 |
| 网页 / PPT / 社交卡片 | guizang 三件套 | 由插件技能提供，输出单 HTML 文件 |
| 金融数据 | `westock` | `~/.local/bin`，已鉴权；细节见技能 `westockdata` |
| Cloudflare 连通性 | `~/Coding/本地工具/cf-check.sh` | — |
| 单页小工具 | `~/Coding/本地工具/*.html` | 番茄钟、乐理练习台、费曼学习法、语速训练；浏览器直接开 |

## 项目内的工具（去项目里找）

- 视频渲染：HyperFrames 优先、Remotion 兜底，浏览器固定在项目内 —— 见 `~/Coding/视频/AGENTS.md`。
- 微信自动化：`scripts/wx.py`、`scripts/brief.sh`、表情包 —— 见 `~/Coding/微信工作台/AGENTS.md`。

## 已移除，勿用

| 工具 | 状态 |
|---|---|
| KoKon 本地生图（`kokon.py` / `kokon.sh`） | 全链路已删；`wx.py gen-send` 返回 `no-kokon`。出图改用现成表情包或 PIL 手绘 |
| `voice-clone-tts`（MiMo 云端配音） | 技能已删；改用 `视频/工具/配音.py` |

## 维护纪律

1. 新工具只在**一处**放实体；跨项目共用才往本表加一行。
2. 工具删除后立刻在本表标「已移除」，别留可执行命令误导 Agent。
3. 本表及 Home Repo 内任何文件都**不写密钥、账号、真实姓名、邮箱、手机号、域名**；配置指向本机 keyring / `.env` / 对应项目的私有档案。
