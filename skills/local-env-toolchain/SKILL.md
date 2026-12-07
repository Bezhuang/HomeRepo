---
name: local-env-toolchain
description: 本机（macOS）开发环境与工具链的权威契约：Python/Node 运行时与解释器/shim 路径、pip/pnpm 装包与依赖执行、命令该怎么跑与用哪个版本、本地服务与端口（含代理 7897）、OCR/配音/转写/生图/视频/Office/公文等 CLI 工具入口。当 Agent 需要确认「用哪个 Python/Node、包怎么装、这条命令怎么执行、服务或端口是否可用、某工具在哪、环境报错怎么修」时，先加载本技能再动手，不要凭记忆猜运行时或路径。在 ~/Coding 下工作时同样适用。
---

# 本机环境与工具链契约

> 本技能是原来根目录 `AGENTS.md`（54K）的正式归宿。**读法（渐进披露）**：正文 `SKILL.md` + `references/env-contract.md` 的「现状速查表」是开工必读；env-contract 其余正文只在遇到具体问题时按需 grep 对应段落，不要整份通读。查工具读 `references/tool-map.md`。

## 三条最硬的规则（先记住）

1. **Python 只有一处**：brew `python@3.13` 全局，`python3 -m pip install <pkg>`。禁 venv / 系统 3.9 / conda / LibreOffice 内置 Python。**uv 已装但禁用**——不要用 uv 建环境或装包（它 2026-11-30 实测在 `/opt/homebrew/bin/uv`，只因别处可能用到而保留，本机开发一律 pip 全局）。
2. **Node 只有一套**：brew node 26 + pnpm 12。`~/.local/bin/{node,npm,npx}` 已建 shim 指向 brew；脚本里写 `"$HOME/.local/bin/node"` 或 `/opt/homebrew/bin/node`，不依赖 PATH（pnpm 无 shim，各端 PATH 均含 `/opt/homebrew/bin/pnpm`，裸命令可用）。registry npmmirror：**npm 生效配置在 `~/.npmrc`，pnpm 生效配置在 `~/Library/Preferences/pnpm/auth.ini`**（pnpm 12 是原生二进制，虽 `~/.npmrc` 也存在同值，但 pnpm 不读它）。`pnpm dlx` 跑临时工具；`@remotion/cli` 必须 `pnpm --package=@remotion/cli@<ver> dlx remotion`。
3. **境外站点先探测代理**：7897 常不通（Clash Verge 内核未必在跑）。先 `nc -z 127.0.0.1 7897`，通了再 `export all_proxy=http://127.0.0.1:7897`（仅当前命令/会话生效）；不通先启动 Clash Verge，别盲目 export 到无人监听的端口。pypi / npm / pnpm / modelscope 走国内镜像，直连正常、无需代理。详见 env-contract「网络与代理」节。

## 工具速查（详细见 references/tool-map.md）

| 场景 | 用什么 |
|---|---|
| 文档（docx/pptx/xlsx/pdf） | DSH 官方 `office` 系 + `pdf` 技能 |
| 公文 | `gongwen` 工具（check/optimize/md2docx/template…） |
| 视频 | **HyperFrames 优先**（`pnpm dlx hyperframes`），Remotion 次要 |
| 配音 | `视频/工具/配音.py`（Qwen3-TTS 克隆+情感） |
| 转写/字幕 | `视频/工具/转写.py`（Qwen3-ASR） |
| OCR | `vision-ocr`（Apple Vision，禁 Tesseract） |
| 生图 | `本地工具/kokon/kokon.py` |
| Office 转换 | `lo`（LibreOffice 封装） |
| 网页/PPT/卡片 | guizang 三件套 |

## 办公交付闭环（docx/xlsx/pptx/pdf，必须走完）

参照 2026 大厂文档流水线（读取→编辑→交付→**视觉质检→回修**）。Markdown 只是中间产物，**不是交付物**；交付前必须过视觉质检环。

| 阶段 | 工具 | 要点 |
|---|---|---|
| ① 读取/看懂 | `office` 工具 / `markitdown` / `pdf`（PyMuPDF 优先）/ 扫描件 `vision-ocr` | 有表格用 pdfplumber；扫描件走 vision-ocr，不用 pytesseract |
| ② 编辑源文件 | DSH 官方 `office` 系（在 run 内直接用 `office_render`/`office_convert`/`office_recalculate`） | 改文字动 run 不动 `paragraph.text`；中文字体补 `w:eastAsia`；保留原文件除非明确要求覆盖 |
| ③ 交付转换 | `office_convert` / `lo`（LibreOffice 封装）；公式重算用 `office_recalculate` | openpyxl 写公式无计算值，需重算；写 DataFrame 会丢其他 sheet/公式/格式，禁直接覆写已有工作簿 |
| ④ 视觉质检 | `office_render` 渲染成图 → 看图（read_image / 多模态）查排版缺陷：溢出、重叠、错页、中文字体缺失 | PPT 文字溢出/遮挡必须渲染检查；重点看首页与含中文的表 |
| ⑤ 回修复核 | 有缺陷 → 回 ② 修 → ③ 重转 → ④ 复检，直到通过 | 这一步是「代工」与「代读」的分界线，不能省 |

公文场景：② 换 `gongwen`（check/optimize/md2docx/template），交付后同样走 ④⑤；版头/版记/页码用 gongwen 的 header/footer/pagenum。

## 其他工场技能

`video-workbench`（视频工场流程）。微信工场的铁律不在这里——直接用 `~/Coding/微信工作台/AGENTS.md`（原地保留，`scripts/brief.sh` 依赖同目录的 PEOPLE.md / PROFILE.md）。