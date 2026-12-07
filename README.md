# ~/HomeRepo — Home Repo

> 这页是给人看的：**我有什么工具、在哪、一条命令怎么用**。
> 给 AI 的规则在 `AGENTS.md`，技能在 `skills/`（见文末）。

设计遵循 Matt Pocock 的 [Home Repo Pattern](https://www.aihero.dev/the-home-repo-pattern)：用一个仓库集中存放跨项目共享的技能、规则与工具，Agent 从它启动，按指针进入各个项目仓库。这样不必把同样的配置复制到每个项目，跨项目的改动也能在同一个会话里完成。

## 目录结构（2026-12-07 定稿）

- **`~/HomeRepo`**（本仓库）：git 仓库，只装共享层 —— `AGENTS.md`、`skills/`、`tools/`、本页。已推送 GitHub 仓库 `HomeRepo`。
- **`~/Coding`**：真实项目容器，6 个项目目录，**不在任何 git 仓库里**。

Agent 从 `~/HomeRepo` 启动，按 `AGENTS.md` 的指针进 `~/Coding/<项目>`。

> `tools/` 与 `本地工具/` 的区别：`tools/` 在 git 里，只放索引（`INDEX.md`，换电脑 clone 就有）；`本地工具/` 在 `~/Coding`，放的是实体程序。一个是地图，一个是仓库。

## 六个项目（在 `~/Coding/`）

| 目录 | 干什么 |
| --- | --- |
| `微信工作台/` | 微信自动化：收发消息、朋友圈、人设与账本 |
| `视频/` | 视频制作：`项目/`（每片一夹）+ `资源/` + `工具/`，HyperFrames 优先 |
| `琴房/` | 练琴、扒谱、写歌（素材 + 工程） |
| `本地工具/` | 自建小工具（下面是清单） |
| `Chrome插件/` | 浏览器扩展 |
| `个人财务/` | 持仓追踪（敏感，不进 git） |

---

## 本地工具（都用一条命令）

以下命令的项目路径都以 `~/Coding/` 为根。

### 文字识别

```bash
vision-ocr 图片.png            # Apple Vision，中英日韩自动；PDF 直接传
vision-ocr 图片.png --json     # 带坐标的 JSON
```

### 配音（克隆你的声音 + 情感）

```bash
python3 ~/Coding/视频/工具/配音.py "要念的文本" -o out.wav --instruct "语气自然，语速稍快"
python3 ~/Coding/视频/工具/配音.py 稿子.txt -o out.wav        # 从文件读
```

参考音默认 `~/Coding/视频/资源/素材/my-voice-ref.wav`（3–10 秒最干净）；换声音用 `--ref 别的.wav`。

### 转写 / 字幕时间轴

```bash
python3 ~/Coding/视频/工具/转写.py 录音.wav -o out.json     # 输出分段+时间轴 JSON
```

### Office 转换（LibreOffice 封装）

```bash
lo pdf 报告.docx -o out/        # 转 PDF
lo png 演示.pptx -o pngs/       # 逐页 PNG
lo text 文档.docx               # 提纯文本（别用 --convert-to txt，会卡死）
lo doctor                       # 自检
```

### 文档转换

```bash
markitdown 任意文档.pdf > out.md     # Word/PDF/PPT/Excel → Markdown
```

### 视频渲染

```bash
cd ~/Coding/视频 && pnpm dlx hyperframes@0.8.230 render --output out.mp4
```

渲染环境（浏览器路径等）见 `~/Coding/视频/AGENTS.md`。

### 网页 / PPT / 社交卡片

直接说「用 guizang 做」，技能自带模板，输出单 HTML 文件。

### 其他小脚本

| 工具 | 作用 |
| --- | --- |
| `~/Coding/本地工具/cf-check.sh` | Cloudflare 连通性检查 |
| `~/Coding/本地工具/chrome-opt/chrome-status.sh` | Chrome 进程内存 / GPU 状态 |
| `~/Coding/本地工具/番茄钟.html` 等 | 单页小工具，浏览器直接开 |

### 已移除，勿用

- **本地 AI 生图（KoKon）**：`kokon.py`、`kokon.sh`、KoKon.app 均已删除。微信配图用现成表情包或 PIL 手绘说明图。

---

## 外部技能（全局，不在本仓库）

一套 31 个工程/生产力技能，全局装在 `~/.agents/skills/`，来自开源项目 `mattpocock/skills`。常用的是 `/grill-with-docs`（动手前把需求问穿）和 `/tdd`。

- **首次在某个仓库用之前**，先跑一次 `/setup-matt-pocock-skills`（问 issue tracker、triage 标签、文档目录），否则拆票和评审类技能不知道往哪发。
- 更新：`export all_proxy=http://127.0.0.1:7897 && npx skills@latest update -g`
- 规则与主链路见 `AGENTS.md` 的「外部技能」一节。

## 环境（一句话）

- **Python**：brew 3.13 全局，`python3 -m pip install 包`（清华源已配）。没有 venv。
- **Node**：brew node 26 + pnpm 12（npmmirror）。
- **语音模型**：Qwen3-TTS 1.9G + Qwen3-ASR 693M，在 `~/.cache/modelscope`。
- **境外网站**：先探测 `nc -z 127.0.0.1 7897`，通了再 `export all_proxy=http://127.0.0.1:7897`。
