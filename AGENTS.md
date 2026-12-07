# AGENTS.md — Home Repo

这是我的 Home Repo（`~/HomeRepo`）：**跨项目共享的技能、规则、工具和文档只存一份，在这里**。所有 Agent 会话从这里启动，要改哪个项目就按下面的路径过去，先读那个项目的 `AGENTS.md` 再动手。

**本仓库只装共享层，没有项目代码**：项目实体在 `~/Coding/`，各自保留代码、素材、历史和自己的规则。旧路径 `~/Coding` 不再是本仓库的软链，而是真实的项目容器；因此本仓库天然干净，无需靠 `.gitignore` 挡项目目录。

## 开工与收工

- 加载技能：`local-env-toolchain`（环境与工具链）、`memory`（记忆）、`video-workbench`（视频）。技能实体在 `skills/`，Agent 技能目录里的条目是软链。
- 收工按 `memory` 技能做一次反思（评估 → 提取 → 异常处理）。
- 人看的工具清单在 `README.md`。

## 三条最硬的规则

1. **Python 只有一处**：brew `python@3.13` 全局，`python3 -m pip install <pkg>`。禁 venv / uv / 系统 3.9 / conda / LibreOffice 内置 Python。
2. **Node 只有一套**：brew node 26 + pnpm 12。脚本一律用 `$HOME/.local/bin/{node,npm,npx}` shim（指向 brew），不裸写命令；`@remotion/cli` 必须 `pnpm --package=@remotion/cli@<ver> dlx remotion`。
3. **境外站点先** `export all_proxy=http://127.0.0.1:7897`（先探测端口是否在听）。

## 外部技能（mattpocock/skills）

- 一套 31 个工程/生产力技能，全局装在 `~/.agents/skills/`，来源 `mattpocock/skills`，锁文件 `~/.agents/.skill-lock.json`。**实体不在本仓库**（本仓库 `skills/` 只放自己写的），换电脑要重装。
- **在任何仓库第一次动用它们之前，先跑一次 `/setup-matt-pocock-skills`**：它问 issue tracker（GitHub / Linear / 本地文件）、triage 标签、文档目录。不跑的话 `/to-spec`、`/to-tickets`、`/triage`、`/implement` 不知道往哪发。
- 主链路：`/grill-with-docs`（问穿需求，顺带建 GLOSSARY 和 ADR）→ `/to-spec` → `/to-tickets` → `/implement`（内部驱动 `/tdd`，收尾 `/code-review`）；`/improve-codebase-architecture` 每隔几天跑一次。
- 重装/更新：`export all_proxy=http://127.0.0.1:7897 && npx skills@latest add mattpocock/skills -g -y --skill '*' --full-depth`（不挂代理克隆必超时）。**别加 `-a '*'`**——那会在 home 下建 40 多个纯软链的隐藏目录；只给某个 agent 挂才用 `-a <agent>`。

## Other Repos

均为本地目录、无 remote、尚未 git init，因此暂不能用 worktree 并行。进去前先读该目录的 `AGENTS.md`（若有）。

- 微信工作台（微信自动化、人设与账本）：`~/Coding/微信工作台`。**先读它的 AGENTS.md**；工作目录固定在那里，发消息前核对称呼与会话标题。
- 视频（自媒体视频工场）：`~/Coding/视频`。**先读它的 AGENTS.md**（渲染环境权威：浏览器与 HyperFrames/Remotion 路径）。
- 琴房（练琴、扒谱、写歌）：`~/Coding/琴房`。
- 本地工具（自建小工具：vision-ocr、乐理练习台、个人主页）：`~/Coding/本地工具`。
- Chrome插件（浏览器扩展）：`~/Coding/Chrome插件`。
- 个人财务（持仓追踪）：`~/Coding/个人财务`。**敏感信息，不进本仓库**。

> 已删除、勿再指向：`qwen4-deploy/`、`音乐修音/`（用户本人删除）。

## 隐私红线

**所有针对本 Home Repo 的操作都必须先脱敏**——这是最高优先级的硬规则，适用于读取、编辑、新增、提交、推送、公开等一切动作。

- 本仓库是**公开**仓库：任何写入的内容都可能被任何人看到且不可撤回。动手前先自问「这段内容泄露我的个人信息吗？」——是 → 不写、不提交、不推送。
- **不得跟踪任何个人信息、密钥、token、隐私文件**：`.env`、`credentials*`、真实姓名、GitHub 账号名、邮箱、手机号、私有域名、账目、家庭称呼一律不进仓库（`.gitignore` 已列出相关文件）。git 提交身份固定为 `home-repo <home-repo@localhost>`，不用本机真实姓名邮箱。
- `skills/memory/references/` 下的 `user.md`、`project.md`、`wechat-lessons.md`、`worklog.md`、`worklog-index.md`、`wechat-archive.md` 为私人记忆，只在本地存在，不随仓库分发；`lessons.md` 为通用踩坑，可入库（已脱敏）。
- 指向外部服务时只写服务名或通用形式，**不写带账号名的 URL**（如 `github.com/<用户名>/...`）。
- 推送前必须全量扫描待提交内容（姓名、邮箱、手机、域名、账号名、token、私钥），确认零命中；发现命中先脱敏再推送。
