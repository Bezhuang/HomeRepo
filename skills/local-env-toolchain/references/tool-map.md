
> 2026-11-18 瘦身：已删 Agentero 科研技能 8 个（paper-reader/deep-research/idea-evaluator/research-paper-writing/acdemic-drawing/agentero-cli/vault-normalizer/openui-blocks）、docx-pro/pptx/xlsx（改用官方 office）与 markitdown-skill（命令仍在，技能不需要）。下表只留现存技能。

# Skills × 运行时对照（2026-11-22 实测）

> 环境：python3 = brew python@3.13（全局 site-packages）、node = brew node 26 + pnpm 12（npm 生效配置 `~/.npmrc`、pnpm 生效配置 `~/Library/Preferences/pnpm/auth.ini`）、无 venv/nvm；uv 已装但禁用。
> ⚠️ 不要假设 PATH 里的 node：脚本一律用 `$HOME/.local/bin/{node,npm,npx}` shim（指向 brew）或 `/opt/homebrew/bin/node`。版本去 env-contract 速查表查。
> 技能库现状（2026-12-07 实测）：**自研技能 4 个的实体在 `~/Coding/skills/`**（local-env-toolchain / memory / office-batch / video-workbench），`~/.agents/skills/` 里它们是软链；安装技能 5 个仍是 `~/.agents/skills/` 实体，`westockdata` 实体在 `~/.workbuddy/skills`。**CodeBuddy 已删**。DSH 插件（guizang/gongwen/browser/playwright）若干。其它技能位置见当前会话 catalog，不要只信本表。

## ① 纯提示型：零运行时，随时可用

| skill | 能做什么 | 触发说法 |
|---|---|---|
| `grill-me` | 拿方案来拷问，逐个决策分支问到共识 | 「grill me 这个设计」 |
| `humanizer-zh` | 去中文写作的空话/模板腔 | 「润色这段」 |
| `guizang-voice` | 读/记个人语气档案 | 「按我的口吻写」 |
| `memory` | 记忆：开工读索引、收工反思；替代已卸载的 dsh-light-memory | 自动 |
| `dsh-badge` | 加 powered-by-dsh 徽章 | 「加 dsh 徽章」 |
| `modern-web-guidance` | **MANDATORY 先跑**：HTML/CSS/客户端 JS 现代最佳实践检索（弹窗/深色模式/容器查询/视图过渡/表单/无障碍/CWV）；后端/infra 琐碎任务不触发 | 「写网页/CSS/前端 JS」→ 先跑它 |
| `chrome-extensions` | Chrome 扩展 Manifest V3 开发/调试/发布最佳实践 | 「Chrome 扩展/manifest.json/content script/chrome.\* API」 |

## ② Python 型：全部就绪（brew python 全局）

| skill | 能做什么 | 依赖 | 状态 |
|---|---|---|---|
| **`office-docx`**（官方） | docx 建/读/改/修订/批注 | python-docx + `office_render` | ✅ 已实测：建表→出图→转 PDF 全通 |
| **`office-pptx`**（官方） | pptx 建/读/改/版式 | python-pptx + `office_render` | ✅ |
| **`office-xlsx`**（官方） | 表格/公式/透视/重算 | openpyxl + `office_recalculate` | ✅ |
| `pdf` | 抽文本表格、建 PDF、合并拆分、填表单 | **优先 pymupdf（fitz）**；表格 pdfplumber、建 PDF reportlab、简单拆合用 pypdf 兜底 | ✅；**不用 PyPDF2（已停维、本机未装）**；OCR 用 vision-ocr，不用 pytesseract |
| `tailored-resume-generator` | 按 JD 定制简历 | 纯 SKILL.md（用 python-docx 出稿） | ✅ |
| `office-batch` | 占位符模板批量（docx/xlsx/pptx）+ 跨源信息→Excel | brew python 全局（python-docx/openpyxl/python-pptx） | ✅ 实测；交付前走办公交付闭环视觉质检 |

## ③ Node / pnpm 型

| skill | 能做什么 | 怎么跑 | 状态 |
|---|---|---|---|
| `remotion-video-toolkit` | React 写程序化视频、渲染 MP4 | `pnpm --package=@remotion/cli@<速查表版本> dlx remotion …`（版本去 env-contract 速查表查） | ✅ |
| `guizang-page-skill` | 文档 → 精排单页 HTML + PDF/长图 | `scripts/export.mjs`（puppeteer-core） | ✅ |
| `guizang-ppt-skill` | 横翻网页 PPT（杂志风/瑞士风） | 单 HTML，无构建 | ✅ |
| `guizang-social-card-skill` | 小红书图文/实况照片/公众号封面 | 同上 | ✅ |
| `baoyu-slide-deck` | 大纲+风格 → 逐页幻灯片图 | `scripts/merge-to-pdf.ts` / `merge-to-pptx.ts` | ⚠️ 需 tsx 运行时 |
| `westockdata` | 金融数据（行情/财报/研报/龙虎榜） | `westock` 命令（~/.local/bin，0.0.11；鉴权 status/fetch/set/clear，本机 READY） | ✅ 免费 |
| `gongwen-skill`（插件） | 公文 25 类：检查/修复/模板/样式学习/md2docx | `tools.gongwen` | ✅ 走工具，不需要 CLI |

## ④ 缺工具，当前跑不了

| skill | 卡点 |
|---|---|
| `browser-skill` | 依赖注入的 `bsk_*` 工具，本会话未注入 |

## ⑤ 怎么选（一句话）

- 写字/排版：官方 office 系（docx/pptx/xlsx）+ pdf、gongwen；出 PDF 统一 `lo pdf`。
- 视频：remotion（写 React）或 hyperframes（写 HTML/GSAP），都走 `pnpm dlx`。
- 配音：`视频/工具/配音.py`（Qwen3-TTS 本地克隆+情感）；转写字幕 `视频/工具/转写.py`（ASR MLX 本地）。VoiceStudio.app / voice-clone-tts（MiMo 云，无 key）均已删。
- 图：本地 AI 生图已移除（kokon 已删，勿用旧命令）；截图 OCR vision-ocr；微信配图用现成表情包或 PIL 手绘。
- 数据：westockdata（免费，已鉴权 READY；neodata-financial-search 已不在本机技能库）。
- 网页/PPT/卡片：guizang 三件套（HTML 直出）；前端/扩展先跑 modern-web-guidance、chrome-extensions。
