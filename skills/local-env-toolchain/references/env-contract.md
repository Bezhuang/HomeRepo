# AGENTS.md — 环境契约（所有 Agent 必读）

> **读法**：开工只读下面的「现状速查表」；正文规则按当前任务 grep 定位（Python / Node / OCR / LibreOffice / 乐谱 / 网络 等），不要每次整份通读。
> 本文件在 `~/HomeRepo/skills/local-env-toolchain/`；Agent 从 Home Repo（`~/HomeRepo`）启动时加载。
> 2026-11-06 合并：原 `环境盘点.md` 的清单已并入本文件末尾「附录 · 环境清单」，**按需查阅即可，不必每轮细读**。

## 现状速查表（唯一真相源）

> **本表是全环境唯一的易腐烂值真相源**：版本号、端口、路径、数量集中在此，正文规则一律引用本表、不重复硬编码。
> **改环境时只改本表 + 对应规则段落**，不要在正文里另写一个数字；发现两处不一致，以本表为准并回头修正正文。
> 本表只记「当前是什么」；「为什么这样定 / 禁止什么 / 怎么用」仍写在各规则段落。

### 运行时与包管理

| 项 | 当前值 | 关键约束（详见正文） |
| --- | --- | --- |
| Python | brew `python@3.13`，**3.13.18** | 解释器 `/opt/homebrew/opt/python@3.13/bin/python3.13`，经 `~/.local/bin` shim；**唯一全局环境**，禁 venv/uv/pyenv/conda/系统 3.9/LibreOffice 内置 |
| Python site-packages | `/opt/homebrew/lib/python3.13/site-packages`，**134 个包**（2026-11-30 实测） | pip 源与 `break-system-packages` 写在 `~/.config/pip/pip.conf`（另含 `timeout=60`、`trusted-host`），装包不加 flag |
| pip | 26.2.2 | `python3 -m pip install <pkg>` 唯一入口 |
| Node | brew `node` 26，**26.13.1** | `/opt/homebrew/bin/node`；`~/.local/bin/{node,npm,npx}` shim 指向它。**脚本一律用 shim 绝对路径，不依赖 PATH**（各端 PATH 不同） |
| pnpm | **12.21.0**（原生二进制，非 node 脚本） | 包管理唯一入口。registry 只认自己的配置 `~/Library/Preferences/pnpm/auth.ini`，**不读 `~/.npmrc`**（见正文「Node 与 pnpm」） |
| WorkBuddy 自带 node | v22.22.2 | 仅供该 App，不参与开发 |
| npm（随 Node） | 11.20.0（`/opt/homebrew/bin/npm`） | 随 brew node 而来，不拿来装包；沙箱 runtime 里另有 npm 10.9.8 |

### 视频 / 生图引擎

| 项 | 当前值 | 关键约束（详见正文） |
| --- | --- | --- |
| HyperFrames（首选） | **0.8.230**，`pnpm dlx hyperframes` | npm CLI（非 skill），node ≥22；HTML/CSS/GSAP 直接出 MP4 |
| Remotion（次要） | **4.0.539**，工程在 `视频/工具/remotion/` | 用 `pnpm --package=@remotion/cli@4.0.539 dlx remotion`（必须带 `--package=`），不落 node_modules；版本升级后同步改这里和这条命令 |
| FFmpeg | 9.0.2（brew） | 含 prores_ks / sidechaincompress / loudnorm |
| yt-dlp | 2026.10.26（pip） | `/opt/homebrew/bin/yt-dlp` |
| KoKon 生图服务 | `127.0.0.1:39151` | CLI 按需拉起；生图走 CLI（MCP 有 60s 上限） |
| LibreOffice | **26.2.7.3**（brew cask `libreoffice-still`，2026-11-30 实测） | 统一走 `~/.local/bin/lo`，禁直接调内置 Python（见正文「LibreOffice」节） |

### 语音

| 项 | 当前值 | 关键约束（详见正文） |
| --- | --- | --- |
| ASR（主力） | `视频/工具/转写.py`：Qwen3-ASR-0.6B-4bit（MLX，本地） | 纯本地；模型缓存在 `~/.cache/modelscope`；长音频须显式传 `language` + `chunk_duration`，否则整段只出一个词（见 A5.2） |
| TTS（主力） | `视频/工具/配音.py`：Qwen3-TTS-12Hz-0.6B-Base-8bit（MLX，本地克隆+情感） | 本地优先、需 `--ref` 参考音（默认 `视频/资源/素材/my-voice-ref.wav`）；edge-tts 7.3.1（云端、不能克隆）仅在本地失败时兜底，生产建议 `--no-fallback`。VoiceStudio / OmniVoice / MiMo TTS 均已删 |

### 端口

| 端口 | 用途 | 状态 |
| --- | --- | --- |
| **7897** | 全局代理 `all_proxy`（Clash Verge mixed-port） | **按需开启**：2026-11-30 实测端口未监听（Clash Verge 内核未起）。境外站点先探测 `nc -z 127.0.0.1 7897`，通了再 export；不通先启动 Clash Verge。详见「网络与代理」节 |
| **39151** | KoKon 本地生图服务 | 在用，CLI 自动拉起 |
| ~~5987~~ | 原 LM Studio 本地小模型 | **已废**（工具/数据已删，端口不通） |
| ~~3900~~ | 原本地服务 | **已废**（不再使用） |

### 关键路径

| 路径 | 是什么 | 状态 |
| --- | --- | --- |
| `~/Coding/本地工具/vision-ocr/` | OCR 源码与说明（`~/.local/bin/vision-ocr` 指向它） | **在用**，唯一 OCR 实现，禁 Tesseract |
| `~/Coding/本地工具/kokon/` | KoKon 生图 CLI 入口 | 在用 |
| `~/.local/bin/lo` → `~/Coding/本地工具/lo-office/` | LibreOffice 统一入口 | 在用，禁直接调内置 Python |
| `~/.cache/modelscope` | 模型缓存 | 在用 |
| `~/.cache/remotion/chrome-headless-shell` | Remotion 渲染用浏览器 | 在用（HyperFrames 自带 chrome 已删） |
| ~~`~/.zcode`~~ | 原 zcode | **已删除** |
| ~~VoiceStudio.app / `~/Coding/VoiceStudio`~~ | 原本地 TTS | **已删除**，配音改走 `视频/工具/配音.py`（Qwen3-TTS MLX 本地） |
| ~~scorelib / Rust guitarpro crate~~ | 原 Guitar Pro 库 | **已废弃**，读写改走 PyGuitarPro |

### 数量

| 项 | 当前值 |
| --- | --- |
| Python 已装包 | **134 个**（2026-11-30 实测；附录 A1 旧清单滞后） |
| `~/.agents/skills/` 技能 | **9 个**（local-env-toolchain、memory、pdf、remotion-video-toolkit、**office-batch**、grill-me、chrome-extensions、modern-web-guidance、video-workbench）。neodata-financial-search 已不在；权威源唯一在此目录，其它 harness 一律软链 |
| `~/.workbuddy/skills/` | 5 条目 = 4 软链（local-env-toolchain/memory/office-batch/video-workbench）+ 1 实体（westockdata，权威源无、按「采纳」规则保留） |

> 已下线、不再存在的本地能力（LM Studio 本地小模型、zcode、VoiceStudio、OmniVoice、云端 MiMo TTS、scorelib）只在表内留一行「已废/已删」作墓碑，正文不再当作可选方案描述。

## 运行时唯一来源

| 运行时        | 唯一来源            | 规则（具体版本/路径见「现状速查表」）                                                                                                                                                                                                                                 |
| ---------- | --------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Python** | brew python@3.13 | `python3`/`pip3` 指向 brew 解释器（见速查表）。装库直接 `python3 -m pip install <pkg>`，落 brew site-packages（pip.conf 已含清华源 + `break-system-packages=true`，无需加 flag）。**无 venv、无 pyenv；uv 已装但禁用**。注：agent shell 里裸 `python3` 实际命中 `/opt/homebrew/opt/python@3.13/libexec/bin/python3`（PATH 更靠前，仍是 3.13.18），`~/.local/bin` shim 是给 PATH 不含 libexec 的端兜底 |
| **Node**   | brew node 26 | 走 `/opt/homebrew/bin/node`（版本见速查表）。pnpm 由 brew 单独装，**包管理一律 pnpm**；nvm 已删除。**WorkBuddy 自带 node 只给那个 App 用**，不参与开发 |
| **包管理**    | brew / pip / pnpm | 系统级 brew；Python 用 pip 装全局；Node 用 pnpm（npm 的 `~/.npmrc`、pnpm 的 `~/Library/Preferences/pnpm/auth.ini` 都已设 npmmirror）；全局保持干净 |

> ⚠️ **Agent 工具 shell 非交互、不加载 `.zshrc`**：实测裸 `python3` 命中 `/opt/homebrew/opt/python@3.13/libexec/bin/python3`（PATH 第 4 位，先于 `~/.local/bin` 的第 5 位），版本仍是 brew 3.13.18；`~/.local/bin` shim 给 PATH 不含 libexec 的端兜底。保险可用速查表里的绝对路径。**禁用**系统 3.9、conda、LibreOffice 内置 Python、任何 venv、uv 建环境。装完用同一解释器验证 import。
>
> **GUI App 的 PATH（2026-11-18 起）**：DSH / WorkBuddy 进程默认只有 `/usr/bin:/bin:/usr/sbin:/sbin`（即系统 3.9.6）。已写 LaunchAgent `~/Library/LaunchAgents/local.setenv.path.plist`，登录时把全局 PATH **覆盖式**设为 `~/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin`（2026-11-30 实测 `launchctl getenv PATH` 已生效）。⚠️ 副作用：这份 PATH 不含 `~/.cargo/bin`、`~/Library/pnpm/bin`、`~/.lmstudio/bin`、JAVA_HOME/bin、`/opt/homebrew/sbin`，**GUI App 的 PATH 与交互 shell 差异大**；GUI 里需要这些工具时用绝对路径。已运行的 App 必须重启才继承新 PATH。Agent 工具 shell 不受影响（harness 自行注入 PATH）。

## Python：brew 单一全局环境（2026-11-18 起）

> 2026-11-18 迁移：删掉 uv 与原来的 `~/.venvs/main`（901M），改用 brew `python@3.13` 的全局 site-packages。全机只有这一个 Python 环境。本段文字里出现的 `~/.venvs/main` 均指**已删除**的旧环境。

- **解释器**：见速查表（brew python@3.13 绝对路径）。`~/.local/bin/{python3,python,pip3,pip}` 是指向它的 shim，任何 shell（含 Agent 非交互 shell）裸 `python3` 都命中。
- **装包**：`python3 -m pip install <pkg>`。`~/.config/pip/pip.conf` 已写死清华源 + `break-system-packages=true`，**不要**再加 `--break-system-packages`、**不要** `--user`、**不要建 venv**。
- **为什么不是 brew 最新的 3.15**：`ctranslate2`、`tokenizers`、`faster-whisper` 没有 cp315 wheel（源码编译要 Rust/CMake），转写链会断；3.13 全部有轮子。3.15 已卸载。
- **升级 Python 的代价**：brew 换大版本（3.13→3.14）会使 site-packages 换路径、速查表所列全部包都会失效。升级前先 `python3 -m pip freeze > ~/pip-backup.txt`，升级后重装。
- **禁止**：venv / uv / pyenv / conda / 系统 3.9 / LibreOffice 内置 Python 当入口。uv 虽已装（`/opt/homebrew/bin/uv`，2026-11-30 实测 0.13.9）但不得用来建环境/装包，本机开发一律 pip 全局。
- 迁移前清单：`~/.local/.archive/migrate-to-brew-20261118-1554/pip-freeze-main-3.13.16.txt`。
- **家目录 shell 配置**（2026-11-18 同步清理）：`~/.zshrc`、`~/.zprofile`、`~/.bash_profile` 里的 nvm / uv / `~/.venvs/main` 段全部删除；`~/Library/Python/3.9` 已归档到 `~/.local/.archive/py39-library-20261118/`；`~/.config/uv`、`~/.cache/uv`、`~/.cache/node/corepack`、`~/.npm/_npx` 已清（共释放约 270M）。`~/Library/Caches/pip` 缓存 2026-11-30 实测已不存在（pip cache 为 0，无需 purge）。

## Node 与 pnpm（2026-11-18 起，无 nvm）

- **Node**：brew `node` 26（版本见速查表），`node`/`npm`/`npx` 全在 `/opt/homebrew/bin`。nvm 与 `~/.nvm`（198M）已删除，不再有 `nvm use`、不再有 `.nvmrc`。
  - ⚠️ **各端 PATH 不同**（豆包 shell 会注入自己的 sandbox runtime），所以开发脚本**一律不裸写 node/npm/npx**：用 `$HOME/.local/bin/{node,npm,npx}` shim（已建，指向 brew）或 `/opt/homebrew/bin/node`，或在脚本头导出 `PATH=/opt/homebrew/bin:$PATH`。python 同理有 `~/.local/bin/python3` shim。
- **包管理统一 pnpm**：brew `pnpm`（版本见速查表）。**`~/.local/bin/pnpm` shim 未建**（2026-11-30 核实无脚本引用），裸 `pnpm` 命中 `/opt/homebrew/bin/pnpm`（各端 PATH 均含）；脚本里为稳妥可写 `/opt/homebrew/bin/pnpm`。
  - ⚠️ **pnpm 12 是原生二进制，不读 `~/.npmrc`**：`~/.npmrc` 实际存在（同值 npmmirror，但只对 brew npm 生效）；pnpm 的**生效** registry 落在 `~/Library/Preferences/pnpm/auth.ini`（`pnpm config set registry <url>` 写这里，已设为 npmmirror）。两处值一致，无冲突。
  - 改镜像要**两处都改**：`~/.npmrc`（npm 用）+ `pnpm config set registry`（pnpm 用）。核对办法：`npm config get registry`、`pnpm config get registry`，再用 `pnpm view lodash dist.tarball` 验真实下载域名（应返回 `registry.npmmirror.com`）。
  - 临时跑工具：`pnpm dlx <pkg>`；多 bin 包必须 `pnpm --package=<pkg>@<ver> dlx <bin>`（旧 `~/.npm/_npx` 缓存已随 nvm 删除）。
  - 全局包：`pnpm add -g <pkg>`（落 `~/Library/pnpm`）。
  - **pnpm 默认不跑依赖的构建脚本**（esbuild / sharp / puppeteer 等）：装完这类包功能异常时执行 `pnpm approve-builds` 批准，再 `pnpm rebuild`。
  - **老库强依赖扁平 node_modules**（报「找不到依赖」但明明装了）：在该项目 `.npmrc` 写 `node-linker=hoisted` 切回 npm 式扁平结构。
  - **锁文件不混用**：有 `pnpm-lock.yaml` 就别跑 `npm install`；npm 锁迁徙用 `pnpm import`。
- **WorkBuddy 自带 node**（版本见速查表）只给该 App 用，不参与开发。
- 选型不变：系统级 brew，Node 侧 pnpm，Python 侧 pip。

> 2026-11-22 实测（备查）：`pnpm install lodash` 506ms；`node_modules` 顶层只有软链，实体在 `.pnpm/`，与 store 硬链接 **inode 相同**（磁盘一份）；未声明依赖 `require.resolve` 失败（无幽灵依赖）；`pnpm dlx cowsay` 751ms；`pnpm --package=@remotion/cli@4.0.539 dlx remotion versions` 2.4s 跑通且不依赖本地 node_modules（清空 node_modules 后 827ms 复测仍通）。npm 与 pnpm 的 registry 均已 npmmirror，tarball 实测走 `registry.npmmirror.com`。

**npm → pnpm 命令对照**（写脚本/答用户时直接用右边）：

| npm / npx | pnpm |
| --- | --- |
| `npm install` / `npm i` | `pnpm install`（略作 `pnpm i`） |
| `npm install <pkg>` / `-D` / `-g` | `pnpm add <pkg>` / `pnpm add -D` / `pnpm add -g` |
| `npm uninstall <pkg>` | `pnpm remove <pkg>` |
| `npm run dev` | `pnpm dev`（`pnpm run dev` 等价） |
| `npx <pkg>` | `pnpm dlx <pkg>` |
| `npx <pkg>@1.2.3` | `pnpm dlx <pkg>@1.2.3` |
| `npm ci` | `pnpm install --frozen-lockfile` |
| `npm ls` | `pnpm list`（`pnpm why <pkg>` 看来源） |
| `npm outdated` / `npm update` | `pnpm outdated` / `pnpm update` |
| npm workspaces | `pnpm-workspace.yaml` + `pnpm -r <cmd>` |
| 从 npm 锁迁移 | `pnpm import`（生成 pnpm-lock.yaml） |

## 工具语言选型（新 CLI 工具，别选错）

| 场景                                        | 用什么             | 为什么                         |
| ----------------------------------------- | --------------- | --------------------------- |
| 新 CLI 工具，Python 生态不占优 + 要**单文件分发 / 毫秒启动** | **Rust 编译**     | 单二进制、无运行时依赖、启动毫秒级           |
| 文档 / 音频 / ML 处理                           | **Python**（继续用） | 库生态差距太大，别搬                  |
| OCR / 系统框架类                               | **Swift**（继续用）  | `vision-ocr` 已是最优，**别改别重写** |

## OCR 规则（全局）

| 项        | 规则                                                                                                                                                                                                                             |
| -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **唯一实现** | Apple Vision `VNRecognizeTextRequest`，**`.accurate` 模式**。入口 `vision-ocr`（`~/.local/bin/vision-ocr` → `本地工具/vision-ocr/bin/vision-ocr`），源码与说明在 [本地工具/vision-ocr/](本地工具/vision-ocr/README.md)。支持 PNG/JPEG/HEIC/PDF，纯 Swift 系统框架，零第三方依赖 |
| **语言**   | 一律 `supportedRecognitionLanguages()` **运行时查询**，不硬编码。`vision-ocr --list-langs` 查看；默认取「系统首选语言 ∩ 支持列表」，缺中文/英文时兜底补齐                                                                                                                |
| **禁止**   | 不使用 Tesseract 或任何第三方本地 OCR 库；不新增相关依赖（brew / pip / npm 都不行）。tesseract、leptonica 已从 brew 卸载，不要装回                                                                                                                                 |
| **兜底**   | Vision 不支持的语言或识别失败时，提示用户**可选用在线 OCR**，由用户**显式确认**；在线服务默认关闭，**敏感截图不上传**。`vision-ocr` 本身只在本机跑 Vision，不上传任何文件                                                                                                                     |
| **用法**   | `vision-ocr 图片.png [--json] [-l zh-Hans,en-US] [--min-confidence 0.5]`；PDF 直接传。退出码 2=无文本/失败、3=语言不支持、64=用法错                                                                                                                     |
| **沙箱坑**  | `workspace-write` 文件沙箱下 Vision 报 `CRImageReaderError error 9`（改 TMPDIR/HOME 无效），需 `danger-full-access` 会话；详见工具 README                                                                                                          |

> 技能文档（如 `pdf`、`markitdown-skill`）里出现的 `pip install pytesseract` / `brew install tesseract` 指引**一律作废**，按本节执行。

> 本机原 LM Studio 本地小模型（qwen3.5-2b / 127.0.0.1:5987）**已下线删除**（2026-11-21 核实：LM Studio.app、~/.lmstudio 均不存在，5987 不通）。识图一律走 OCR（`vision-ocr` 认文字）+ 多模态大模型看图的组合，本地不再有模型兜底。

## 目录地图

| 目录          | 是什么          | 里面有什么                                                                                         |
| ----------- | ------------ | --------------------------------------------------------------------------------------------- |
| `琴房/`       | 音乐（237M）      | `练琴/`（94M，曲目/教材/老师视频）、`扒谱/`（78M）、`写歌/`（65M，歌名夹 + 素材 + _项目模板）                                     |
| `视频/`       | 视频制作（1.0G）    | `项目/`（445M，`<项目>/out/成片.mp4` = 唯一交付物）、`素材/`、`模板/`、`工具/`（603M；`工具/remotion/` 为 Remotion 唯一工程，17M、无 node_modules，锁文件只有 `pnpm-lock.yaml`）、`审美/`。**`工具/.local/browser/chrome-headless-shell-mac-arm64`（570M）是 HyperFrames+Remotion 唯一在用的浏览器，绝不能删**（与 `~/.cache/remotion/chrome-headless-shell` 是两份不同用途，后者才是可清的复用源）。**`工作区/` 已不存在**（2026-11-22 核实） |
| `微信工作台/`    | 微信 Agent 工作区 | `AGENTS.md`（启动档）、脚本、人设与记忆、`ledger.md` 账本                                                      |
| `网球教练/`     | 网球发球专项       | `serve-profile.md`、基线视频与抽帧                                                                    |
| `本地工具/`     | 自建小工具        | vision-ocr、番茄钟等单页工具                                                                           |
| `Chrome插件/` | 浏览器扩展        | —                                                                                             |

> `~/.dsh/im` 2026-11-30 实测为**空目录**（旧文档称指向 `~/Coding/微信工作台` 的符号链接，已失效）；微信实体始终在 `~/Coding/微信工作台`。若 dsh-im 插件异常，检查该路径。

## 属地红线（不是重复，是别人的，勿动）

- **`~/.agents/skills/`**：跨 harness 共享的技能**唯一真身库**（清单见速查表，9 个）。其它 harness 一律软链、不存实体副本：WorkBuddy 的 `skills/` 用 `bash 视频/工具/scripts/sync-skills.sh --only <name> --link` 分发（memory、office-batch 亦已手动软链）。**CodeBuddy（~/.codebuddy）已被用户删除**（2026-11-30），不再分发。`~/.workbuddy/skills/` 仅 westockdata 是实体（权威源无、按「采纳」规则保留）。`~/Coding/.agents/skills` 与 `~/Coding/.agentero` 已整体删除——**Agentero 已卸载**，不会再播种。

## WorkBuddy 占用（在用，勿删）

**三套东西，别混为一谈：**

| 位置                                                  | 大小   | 是什么                                                                       | 能不能删                                                                |
| --------------------------------------------------- | ---- | ------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `/Applications/WorkBuddy.app`                       | 978M | WorkBuddy 桌面版 5.9.3（Electron）                                             | **不能删**——插件解密切据时要跑它的 `-e` 取 at-rest 密钥                              |
| `~/.workbuddy/`                                     | 967M | **App 自己的数据目录**（binaries 385M + plugins 326M + app 缓存 85M + logs 64M + …） | 删了 App 会重建；**插件不读它**（实测：把它整个移走，`dsh-connect-workbuddy status` 照常工作） |
| `~/Library/Application Support/CodeBuddyExtension/` | 16K  | **登录态真身**：`Data/Public/auth/workbuddy-desktop.info`                       | **绝不能删**——删了要重新登录                                                   |

**这些不是 WorkBuddy 产物，别一起删：**

- `~/.dsh/workbuddy-vault/{cn,global}/*.json`：dsh-connect-workbuddy **自己的凭据库**（明文 accessToken，中文区到 2026-11-30、国际区到 2027-10-20），插件日常靠它，不靠 App。
- `~/.dsh/.workbuddy-pool.*.json`、`.workbuddy-auth*.json`、`.workbuddy-host-heartbeat.json`：插件运行时状态，持续在写。
- `~/.codebuddy/`（380K）：CLI 的配置/日志，独立于桌面版。

**结论**：WorkBuddy 全家**在用且必须保留**。它同时是——①本机 DSH 的默认模型 provider（`cordis.patch.yml` 的 `agent-default-model.provider: workbuddy`，模型 `deepseek-v4.1-flash`）；②dsh-connect-workbuddy 插件的上游（积分倍率/账号池/签到都靠它）。
**唯一可清**：`~/.workbuddy/logs`（64M，纯日志）与 `~/.workbuddy/app`（85M 缓存）——但省得不多，且 App 下次启动会重建，不建议为此动刀。

## 其他运行时（2026-11-30 实测，速查表未列但存在）

| 运行时 | 状态 | 路径/版本 |
| --- | --- | --- |
| Rust / cargo | 在用（`~/.cargo/bin`，rustup 管理） | rustc / cargo 1.99.1，rustup 1.29.3；rg 15.2.0、fd 10.5.0 也在此 |
| Java | 在用（brew cask openjdk） | brew openjdk **27.0.1.1**（`/opt/homebrew/Cellar/openjdk/...`）；另有 `/usr/bin/java`。交互 zsh 用 `/usr/libexec/java_home`（解析到 27），bash_profile 写死 `-v 25`（两套 shell 可能不一致） |
| Ruby | 系统自带 | `/usr/bin/ruby` 2.6.10（非 brew，不参与开发） |
| Go / Deno / bun | **未安装** | 需要时再装，别假设存在 |
| brew | 在用 | 7.0.18（2026-11-30 实测）；12 个 formula 有可用升级（node/pnpm/ffmpeg/uv 等），版本号未变、非必须 |

## 现成可用的东西（别再找、别另装）

- `edge-tts`（版本见速查表，即附录所列）在 brew python 全局，`~/.local/bin/edge-tts` 直接可用。
- 办公 Python 侧全齐：python-docx / python-pptx / openpyxl / pymupdf / pdfplumber / reportlab / numpy 都在 brew python 全局。
- 音乐侧全齐：music21 / mido / pretty-midi / librosa 都在 brew python 全局。
- CLI 小工具已装：ripgrep（`rg`）/ fd（`~/.cargo/bin`）、yt-dlp / markitdown / edge-tts（pip 装在 `/opt/homebrew/bin`）、westock 0.0.11（`~/.local/bin/westock`，Go 二进制）、**`lo`（LibreOffice 封装，见下）**。
- **gongwen 不是 PATH CLI**：它是 DSH 的 `gongwen-skill` 插件工具（工具名 `gongwen`，子命令 check/optimize/md2docx/template 等），`which gongwen` 找不到属正常，别去 PATH 找或装包。

## LibreOffice（office 转换唯一入口）

> ⚠️ **绝对不要直接调用 LibreOffice 内置 Python**。26.8 起有 ParentLaunchConstraint（修 CVE-2025-14714），
> 外部进程执行 `LibreOfficePython.framework/.../python3.13` 会被 AMFI **SIGKILL(137)**。
> 复制出来重签、`--remove-signature`、主环境 python 加 PYTHONPATH 导 `pyuno`（段错误 139）、`unoserver` **全试过，全无效**。
> 网上「复制 + ad-hoc 重签」的老方案在 26.8 上已失效。

统一用 `lo` 命令（`~/.local/bin/lo` → [本地工具/lo-office/](本地工具/lo-office/README.md)），内部走两条官方通道：

| 通道                                                                                                                          | 用途                                   | 耗时    |
| --------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ | ----- |
| **CLI**：`soffice --headless --convert-to`                                                                                   | 纯格式转换（docx/xlsx/pptx → pdf/png/html） | ~0.8s |
| **宏桥**：代码放 LO 用户 `Scripts/python/`，`soffice "vnd.sun.star.script:xxx.py$run?language=Python&location=user"` 让 LO 自己进程内 exec | 需要完整 UNO API（读页数、改文档对象、逐页导出）         | ~1.2s |

```bash
lo pdf 报告.docx -o out/          # 转 PDF（批量）
lo convert 表格.xlsx out.csv      # 任意格式
lo png 演示.pptx -o pngs/         # 逐页 PNG（多页不会重复第一页）
lo info 文档.docx                 # 页数/类型
lo text 文档.docx                 # 提取纯文本
lo run myscript.py                # 进程内跑任意 UNO 脚本（预置 ctx/desktop/pv/url/RESULT）
lo doctor                         # 自检
```

**坑**：`--convert-to txt` 会无限卡死并生成 800MB 临时文件 → 纯文本一律 `lo text`。

## 乐谱 / Guitar Pro

> 铁律：**Guitar Pro 读写唯一走 Python `PyGuitarPro`**（已装进 brew python@3.13 全局，`python3 -m pip install PyGuitarPro`）。旧版 Rust crate / scorelib 路线已废弃（见速查表「关键路径」墓碑），不要再走。

| 项 | 做法 |
| --- | --- |
| 读写库 | pip 包名 `PyGuitarPro`，**导入名 `guitarpro`**：`song = guitarpro.parse(path)` 读、`guitarpro.write(song, path)` 写（gp3/gp4/gp5）；`song.tracks[].measures[].voices[].beats[].notes` 遍历，`note.effect` 看技法 |
| 辅助分析 | music21 / mido / pretty-midi / librosa 做符号分析、MusicXML 处理 |
| 保真交付 | 保留原 `.gp` / `.gpx` 格式；需要跨格式兼容预览再用 MuseScore / GP8 CLI 转 |
| 验谱 | 用 MuseScore 出图或 GP8 人工打开抽查，确认小节/音符/技法正确 |

**六线谱 MusicXML 要点**（TAB 谱交给 MuseScore 出图时用）：

- `<clef><sign>TAB</sign><line>5</line></clef>` + `<staff-details><staff-lines>6</staff-lines>` + 每弦 `<staff-tuning line="N">`
- 标准调弦（1=高 E）：`{1:64, 2:59, 3:55, 4:50, 5:45, 6:40}`（MIDI）
- 必须显式写 `<pitch>`，否则 MuseScore/GP 渲染不出音高
- 六线谱里 `<string>` 是 **1-based 从上往下**（1=高 E）；写 `<notations><technical>` 时显式给 `<fret>` / `<string>`
- 节奏归一化：OMR 小节和不等于拍号时，用「按比例 + 最大余数法」摊到整数 divisions

**网页内嵌 TAB 六线谱**：alphaTab 浏览器端在 WorkBuddy 预览/file:// 下渲染不可靠，改用 MuseScore 构建期出 SVG（`mscore -o out.svg in.musicxml`），裁剪白底、收紧 viewBox 后 inline 进 HTML。

## 纪律

0. **上下文卫生**：长任务到约 50% 上下文就主动 compact（此时总结质量最高，别等自动压缩）；无关文件不读，构建产物/依赖/锁文件不进上下文。
1. 密钥放各工场 `工作区/.env`，不进对话、不进 git。
2. WorkBuddy 沙箱的 fs 钩子坑（`mkdir EEXIST`、toybox sed/grep）只在 WorkBuddy 会话里存在；普通 shell 不受影响，但脚本写成"先 exists() 再建"更稳。
3. 新增依赖前先查本文末尾「附录 · 环境清单」，有就不装；装完顺手在对应表里补一行。

---

# 附录 · 环境清单（原 环境盘点.md，2026-11-06 并入；按需查阅）

> 本机已装的运行时、包、模型、工具。**建新工场 / 装依赖前先查这里，避免重复安装。**
> 规则契约见本文件上半部分；本附录只记「有什么、在哪、怎么用」。目录地图见上文「目录地图」节。

## A1. Python

| 项                            | 状态                                                                                                                                                                    |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **brew python@3.13** ⭐       | 全局唯一环境，版本见速查表。`python3`/`pip3` 经 `~/.local/bin` shim 指向 brew 解释器（绝对路径见速查表）                                                                  |
| site-packages                | `/opt/homebrew/lib/python3.13/site-packages`（包数量见速查表，含 numpy / scipy / numba，具体版本以速查表及实际 freeze 为准）                                                                        |
| pip 配置                       | `~/.config/pip/pip.conf`：清华源 + `break-system-packages=true`（pip 版本见速查表）                                                                                                |
| 系统 /usr/bin/python3          | 3.9.6，macOS 自带，**不用**                                                                                                                                                  |
| faster-whisper 模型缓存 | **已删除**（2026-12-03：`whisper_small_model` 467M + HF `Systran--faster-whisper-small` 2.6M；包 faster-whisper 1.2.1 仍在，复活须重新下载模型）                                    |
| brew python@3.15             | **已卸载**（无 ctranslate2 / tokenizers / faster-whisper 轮子）                                                                                                                |
| venv / uv / pyenv / conda    | **全部不用**；`~/.venvs/main` 与 `~/Coding/.venv` 已删除                                                                                                                       |

**已装（数量见速查表）**：python-docx、python-pptx、openpyxl、reportlab、pymupdf、pdfplumber、pdfminer.six、pypdf、pypdfium2、pdf2image、numpy、scipy、fonttools、requests、bs4、pyyaml、gradio_client、librosa、numba、music21、mido、pretty-midi、**faster-whisper + ctranslate2 + tokenizers**、av、onnxruntime、soundfile、soxr、**edge-tts**、**Pillow**、**matplotlib**、scikit-learn、PyGuitarPro（导入名 `guitarpro`）。各包版本随升级浮动，以 `python3 -m pip freeze` 为准，不在正文硬编码。

**装包**：`python3 -m pip install <pkg>`（镜像+break-system-packages 已在 pip.conf）。CLI 工具同样 `pip install`，不再用 `uv tool`。

---

## A2. Node

| 项                       | 状态                                                                                     |
| ----------------------- | -------------------------------------------------------------------------------------- |
| **brew node 26** ⭐ | `/opt/homebrew/bin/node`，npm 随行（版本见速查表）。`~/.local/bin/{node,npm,npx}` shim 指向它；脚本用 shim 或前置 `PATH=/opt/homebrew/bin:$PATH`，不裸写命令 |
| **brew pnpm** ⭐ | 包管理唯一入口，版本见速查表（**原生二进制**）；registry = `https://registry.npmmirror.com`，落在 `~/Library/Preferences/pnpm/auth.ini`，**不读 `~/.npmrc`** |
| pnpm store | `~/Library/pnpm/store/v11`（`pnpm store path` 可查；2026-11-22 约 1G）；`pnpm store prune` 回收 |
| DSH 插件系统自带 pnpm          | 内部使用，共用 pnpm store                                                          |
| WorkBuddy node | WorkBuddy 桌面版自带，版本见速查表，仅供该 App，不参与开发                                                          |
| nvm                     | **已删除**（198M）；不再锁版本，Node 跟随 brew                                                       |

---

## A3. 包管理器

| 工具           | 用法                                                                                 |
| ------------ | ---------------------------------------------------------------------------------- |
| **brew**     | 系统级。leaves：ffmpeg、gh、git-lfs、mole、openjdk、pandoc、poppler、qpdf、redis、rustup、tmux；Python/Node 本体也走 brew |
| **pip**      | Python 唯一入口：`python3 -m pip install <pkg>`（清华源 + break-system-packages 已在 pip.conf）        |
| **pnpm**     | Node 唯一入口：`pnpm add -g <pkg>` / `pnpm dlx <pkg>`（npmmirror，镜像写在 `~/Library/Preferences/pnpm/auth.ini`）；不再用 npm 装包。依赖有 build script 时需 `pnpm approve-builds`；老库要求扁平结构时项目内 `.npmrc` 写 `node-linker=hoisted` |

---

## A4. Skills

| 位置                    | 性质                                                                                                                                                        | 处置                 |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------ |
| `~/.agents/skills/` ⭐ | **唯一真身库（9 个，清单见速查表）**：local-env-toolchain / memory / pdf / remotion-video-toolkit / office-batch / grill-me / chrome-extensions / modern-web-guidance / video-workbench（neodata-financial-search 已不在）。其它 harness 一律软链。CodeBuddy 已删。`docx-pro`/`pptx`/`xlsx` 已删，Office 改走 DSH 官方 `office` 系。`~/Coding/.agents/skills` 的 8 个 Agentero 科研技能已删（Agentero 已卸载） | 保留；WorkBuddy 软链已就位 |

> **GUI 自动化优先用 DSH 内置 Computer Use（cua）**（2026-11-14 定）：`cua.getApp / getWindows / getScreenshot / click / scroll / pressKey` 直接操作本机 App，**事件投递到窗口、不移动也不冻结物理指针、不要前台焦点**。`desktop-gui-automation-cua` 已从技能库移除，直接用内置 cua。坐标基于 cua 自己那张截图（会被归一化，别拿 `screencapture` 的 Retina 2x 套），或直接用 `relative:true` 千分比。微信工作台的具体用法见 `微信工作台/wechat/README.md` §0.5。
| `~/.config/raycast/`  | Raycast 活跃扩展                                                                                                                                              | 保留                 |

---

## A5. 能力地图

### A5.1 办公 / 文档

| 能力                           | 状态                                                                                                                                                                   |
| ---------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Word/Excel/PPT/PDF（Python 侧） | ✅ 全在 brew python@3.13 全局                                                                                                                                                          |
| 文档 skills                    | ✅ **DSH 官方 `office` 系**（`office` / `office-docx` / `office-pptx` / `office-xlsx`，内置在 app.asar，走 python-docx/pptx/openpyxl，并解锁 `office_render`/`office_convert`/`office_recalculate`）+ `pdf`（PDF 合并/拆分/表单，官方没有）                                                                                    |
| pandoc / poppler / qpdf      | ✅ brew                                                                                                                                                               |
| **LibreOffice**              | ✅ 版本见速查表（brew cask）。⚠️ **内置 Python 不可直接调用**（AMFI LaunchConstraint，见上文「LibreOffice」节）。统一入口：`lo` 命令（`~/.local/bin/lo` → [本地工具/lo-office/](本地工具/lo-office/README.md)） |
| **markitdown**               | ✅ 已装（pip 全局），命令在 `/opt/homebrew/bin/markitdown`                                                                                                                              |

**LibreOffice 硬坑（2026-11-03 实测）**：26.8 修 CVE-2025-14714 时给内置 Python 加了 ParentLaunchConstraint，
外部进程直接跑 `LibreOfficePython.framework/.../python3.13` 会被 AMFI **SIGKILL(137)**。
复制重签 / `codesign --remove-signature` / 主环境 python 加 `PYTHONPATH` 导入 `pyuno`（段错误 139）/ `unoserver`（无 uno 模块）**全部无效**。
**可用通道只有两条**：①`soffice --headless --convert-to`（CLI，~0.8s）；②把代码放进 LO 用户 `Scripts/python/`，
用 `soffice "vnd.sun.star.script:xxx.py\$run?language=Python&location=user"` 让 LO 自己在进程内 exec（全 UNO API，~1.2s）。
两条都已封装进 `lo` 命令（`convert / pdf / png / info / text / recalc / run / doctor`）。
另：`--convert-to txt` 会无限卡死并生成 800MB 临时文件，纯文本一律走 `lo text`。

### A5.2 语音（ASR/TTS 均本地优先）

| 项                   | 内容                                                                                                                                                                                                                                    |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **ASR（主力，纯本地）** ⭐ | `视频/工具/转写.py`：Qwen3-ASR-0.6B-4bit（MLX 4bit，Apple GPU，模型缓存 `~/.cache/modelscope`，块级时间轴，`--words` 需 ForcedAligner 否则退回块级）；已实测 TTS→ASR 闭环准确（详见 `视频/工具/README-语音.md`）                                      |
| ASR 备选              | `csukuangfj/sherpa-onnx-*`（英文快/草稿）。faster-whisper 包仍在（版本见速查表），但**模型缓存已删**（2026-12-03 清理，见墓碑表）；如需复活须重新下载，且传 numpy float32 不传路径                                                   |
| **TTS（主力，纯本地）** ⭐ | `视频/工具/配音.py`：Qwen3-TTS-12Hz-0.6B-Base-8bit（MLX，克隆+`--instruct` 情感），必须给 `--ref` 参考音（默认 `视频/资源/素材/my-voice-ref.wav`），输出 24k wav + json；已实测本地链路可用（详见 `视频/工具/README-语音.md`）                            |
| TTS 兜底              | edge-tts（版本见速查表，微软云端、不能克隆），仅本地失败时兜底，生产建议 `--no-fallback` 禁用；VoiceStudio / OmniVoice / 云端 MiMo 均已删（墓碑见速查表）                                                                                |

> **配音/转写链路**：`视频/工具/配音.py`（本地 Qwen3-TTS，克隆+情感）→ `视频/工具/转写.py`（本地 Qwen3-ASR 出时间轴）；两者均已实测可用、无需下载模型。`voice-clone-tts` 技能（云端 MiMo）已删。要词级 SRT 用转写 `--words`（需 ForcedAligner）。

**ASR 硬坑（Qwen3-ASR 长音频）**：`转写.py` 调 `model.generate()` 时若不传 `language` 和 `chunk_duration`，整段音频被当成单块，实测 420s 音频只输出一个词（`Stylistic`）。正确用法：`model.generate(audio, language="English", chunk_duration=30, batch_size=4)`，再读 `res.segments` 取块级时间轴。模型缓存 `~/.cache/modelscope` 已存在，无需下载。

**ASR 备选（faster-whisper，模型已删）**：包仍在，传**文件路径**会报 `TypeError: open() got an unexpected keyword argument 'metadata_errors'`——须用 `soundfile` 读成 numpy float32 再传 `transcribe()`；且 HF 的 `Systran/faster-whisper-small` 直连会留 128MB `.incomplete` 残片，modelscope 镜像 `pengzhendong/faster-whisper-small` 可完整下载（484MB）。2026-12-03 已清理全部 faster-whisper 模型缓存（467M+2.6M），复活需重新下载。


### A5.3 图像

| 能力            | 内容                                                                                                                                                                             |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **生图**        | **KoKon.app 本地 Qwen-Image 2.1 Turbo**（离线、免费）。Agent 入口 `本地工具/kokon/kokon.py`（gen / edit / upscale / list / status），见 [本地工具/kokon/](本地工具/kokon/README.md)。KoKon 自带官方 MCP（连接器 `kokon`，npx 版），但 **DSH 单次 MCP 调用 60 秒上限**会取消 90~180 秒的本地生图 → **生图/改图走 CLI，MCP 只用于快查询**。App 开不开都行：CLI 会按需拉起 kokon-service（端口见速查表） |
| **搜图（免 key）** | Wikimedia Commons API：`https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6&gsrsearch=<词>&prop=imageinfo&iiprop=url\|size`                     |
| 搜图（需 key）     | Unsplash API（未配 key）                                                                                                                                                           |
| **OCR**       | Apple Vision `VNRecognizeTextRequest`（`.accurate`），入口 `~/.local/bin/vision-ocr` → `本地工具/vision-ocr/`（路径见速查表）。支持图片/PDF，纯系统框架零依赖，语言运行时查询。**禁用 Tesseract 及任何第三方本地 OCR**                     |

### A5.4 视频

| 项                       | 内容                                                                                                                                                                                                                                   |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **HyperFrames**（首选，版本见速查表） | `pnpm dlx hyperframes`（node ≥22，不是 skill 是 npm CLI）。HTML/CSS/GSAP 直接出 MP4，自带 210 个 catalog 板块与 `check`/`snapshot`/`render`/`beats` 等命令；透明 plate 也用它。见 `视频/AGENTS.md` §6.0 |
| **Remotion**（次要，版本见速查表）    | 唯一工程在 `视频/工具/remotion/`（**17M**，无 node_modules；`视频/工作区/` 已不存在）。**不落 node_modules**——用 `pnpm --package=@remotion/cli@<速查表版本> dlx remotion …` 跑（`@remotion/cli` 有多个 bin，**必须带 `--package=`**，直接 `pnpm dlx` 会报 ERR_PNPM_DLX_MULTIPLE_BINS）。2026-11-22 已 `pnpm import` 生成 `pnpm-lock.yaml` 并删掉 npm 遗留的 365M `node_modules` 与 `package-lock.json`，**`pnpm-lock.yaml` 为唯一锁文件**                                                             |
| 分工（2026-11-18 起）  | **HyperFrames 优先**：能用 HTML/GSAP 讲清楚的片子直接用它出 MP4；Remotion 只在要吃既有引擎（站表/字幕系统/`OffthreadVideo transparent` alpha 合成）或复用已有 timeline 时用。两者可互相喂：HyperFrames 出 plate 给 Remotion 叠，反之亦可                                                                                                                  |
| 浏览器                     | 统一用 Remotion 那份：`~/.cache/remotion/chrome-headless-shell`（571M）。HyperFrames 自带的 `~/.cache/hyperframes/chrome`（193M）**已于 2026-11-03 删除**，渲染一律传 `--browser-executable` 指过去                                                             |
| 注意                      | 曾用 `npm i` 装的 2.1G `node_modules` 已删（2026-11-02）；`pnpm dlx` 验证已通过；Studio/渲染首次会重新拉依赖。版本升级后先重跑 `... versions` 验证。**2026-11-22 已清**：`视频/工具/remotion` 下 365M npm 遗留 `node_modules` 与 `package-lock.json` 全部删除，工程缩到 17M，之后该项目不存在 node_modules，渲染一律走 dlx |
| **FFmpeg**              | 版本见速查表（brew），含 `prores_ks`（透明 ProRes 4444）、`sidechaincompress`（BGM ducking）、`loudnorm`                                                                                                                                                |
| **yt-dlp**              | `/opt/homebrew/bin/yt-dlp`（pip 装，版本见速查表），下载视频/音频素材                                                                                                                                                                                |
| 音乐分析                    | librosa 1.0 + `pnpm dlx hyperframes beats`（演奏类按乐句切镜头用）                                                                                                                                                                                        |

### A5.5 音乐 / 乐谱

| 能力       | 内容                                                                                                                        |
| -------- | ------------------------------------------------------------------------------------------------------------------------- |
| 乐谱 App   | MuseScore（CLI：`/Applications/MuseScore 4.app/Contents/MacOS/mscore`）+ Guitar Pro 8；读写库 PyGuitarPro（版本随升级浮动，以实际安装为准）                  |
| Python 库 | music21 / mido / pretty-midi / librosa / scipy / numba（全在 brew python 全局，含 PyGuitarPro；版本以 `pip freeze` 为准，不在正文硬编码） |

> **边界**：`music21` 仅用于分析、教学、MusicXML 之外的符号操作；Guitar Pro 文件（`.gp3`–`.gp`）的读写走 `PyGuitarPro`。

---

## A6. 系统工具

| 工具                | 用途                                                                                  |
| ----------------- | ----------------------------------------------------------------------------------- |
| **mole**（`mole`）  | Mac 清理与**彻底卸载 App**：`mole uninstall <app>`（默认进废纸篓）、`--dry-run` 预览、`--permanent` 直接删 |
| **vision-ocr**    | `~/.local/bin/vision-ocr`，图片/PDF 文字识别                                               |
| **ripgrep**（`rg`） | `~/.cargo/bin/rg`（cargo 装），极速搜文本；版本见 `rg --version`                                             |
| **fd**            | `~/.cargo/bin/fd`（cargo 装），快速找文件；版本见 `fd --version`                                             |
| ffmpeg / ffprobe  | 音视频处理                                                                               |
| **git**           | 2.54.0 (Apple Git-157)；user 与 email 已在本机 gitconfig 配置（不在此记录）；全局 `credential.helper=osxkeychain`（系统 gitconfig），github.com/gist 有独立条目 |
| **gh**            | 已登录 github.com（keyring，协议 https，scopes gist/read:org/repo），可直接 `gh` 操作；账号名见本机 keyring |

---

## A7. 网络

### 代理可用性自检（先探测再 export，2026-11-30 实测）

> **坑**：7897 常不通——Clash Verge 有 RunAtLoad LaunchAgent 且 root service 在跑，但 GUI/内核未必运行，端口无人监听。此时盲目 `export all_proxy=...7897` 只会让请求报 `Couldn't connect to proxy`。三个层面（当前 shell / `zsh -ic` / `launchctl`）均无代理变量，全靠手动临时 export。
>
> 1. 探测：`nc -z 127.0.0.1 7897 && echo OPEN || echo CLOSED`（或 `lsof -nP -iTCP:7897 -sTCP:LISTEN`）。
> 2. 不通：启动 Clash Verge（`/Applications/Clash Verge.app`，配置 `mixed-port: 7897`），确认端口 LISTEN。
> 3. 通了再：`export all_proxy=http://127.0.0.1:7897`（仅当前命令/会话生效）。当前无 `no_proxy`，访问 127.0.0.1 本地服务时不加代理或另设 no_proxy。
> 4. pypi / npm / pnpm / modelscope 走国内镜像，**直连正常、无需代理**。GitHub / raw.githubusercontent.com / huggingface.co 等境外站点需代理。

| 项           | 内容                                                                                                                                                                |
| ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **代理**      | 先按上方自检探测 7897，通了再 `export all_proxy=http://127.0.0.1:<端口见速查表>`（socks/http 同端口）。**GitHub、raw.githubusercontent.com、huggingface.co 等境外站点直连不通或超时，必须先 export**；pypi / npm / pnpm / modelscope 直连正常 |
| 工具 shell 注意 | Agent 工具 shell 非交互、不加载 `.zshrc`，代理变量不会自动带入，需在命令前显式 export                                                                                                         |
| **B 站登录 / 字幕** | **需要登录态（字幕、大会员内容、个人信息）时，直接让用户提供 `SESSDATA`，别去读浏览器 cookie 文件、别用 `--cookies-from-browser`、别折腾 Downie/AppleScript**——沙箱下 Chrome 的 Cookies 库读取会被系统拒绝（`Operation not permitted`），AppleScript 也报权限违例。让用户：Chrome 打开 bilibili.com 确认登录 → F12 → Network → 刷新 → 点一条 bilibili 请求 → Headers 复制 `Cookie:` 里 `SESSDATA=...` 那串发来。<br>拿到后写进 Netscape 格式 cookies.txt（`SESSDATA\t...`），**优先用 curl 直接调 API**，不要用 yt-dlp（yt-dlp 带 cookie 请求会 412）：<br>`curl -A 'Mozilla/5.0 ... Chrome/131' -H "Cookie: SESSDATA=<值>" -H "Referer: https://www.bilibili.com" "https://api.bilibili.com/x/player/v2?bvid=<BV>&cid=<cid>"` → 取 `data.subtitle.subtitles[].subtitle_url`（补 `https:`）→ 再 curl 该 URL 得 JSON，正文在 **`body[].content`**（不是 location，那是恒为 2 的位置号）。<br>**坑**：高频请求时 B 站 CDN 会串视频字幕（拿到无关内容），必须给 API 和字幕 URL 都加随机 `_=<random>` 参数绕缓存，并对结果做关键词校验（如音阶课须含「音阶/把位/弦」），不合格就重试。 |

---

## A8. 本机必须保留的应用与数据

| 路径                                                  | 为什么要留                                                  |
| --------------------------------------------------- | ------------------------------------------------------ |
| `/Applications/WorkBuddy.app`                       | DSH 当前会话的模型 provider（`deepseek-v4.1-flash`），且插件解密切据要调它 |
| `~/Library/Application Support/CodeBuddyExtension/` | WorkBuddy 登录态真身，删了要重登                                  |
| `~/.dsh/workbuddy-vault/`                           | dsh-connect-workbuddy 自有凭据库                            |
| `~/.agents/skills/`                                 | 跨 harness 技能真身库                                        |
| `~/Library/pnpm`                                    | pnpm 全局包目录 + store（brew pnpm 与 DSH 插件共用，版本见速查表）           |
| `~/Library/Application Support/KokonData/sdcpp/models/` | **生图核心模型，10.7G，绝不能删**：Qwen3VL-8B-Instruct-Q4_K_M（5.0G）、qwen-image-2.1-turbo-Q4_K_M（4.2G）、mmproj-F16（1.16G）、texture_fix_vae（675M）。删了生图链断 |
| `~/Coding/视频/工具/.local/browser/`                | HyperFrames+Remotion 唯一在用的 headless 浏览器（570M），删了渲染失败；`视频/AGENTS.md` 铁律 |

---

## A9. 勿装 / 勿建

| 别装                                       | 用什么代替                                                                                        |
| ---------------------------------------- | -------------------------------------------------------------------------------------------- |
| conda / miniconda                        | brew python@3.13（`/opt` 下现只有 homebrew，不要往回装）                                                    |
| pipx / venv / uv / pyenv                 | 都不用；`python3 -m pip install` 直接进 brew python 全局                                                    |
| Python 3.9 隔离目录 / `~/Library/Python/3.9` | brew python@3.13                                                                             |
| 第三方本地 OCR（Tesseract、leptonica 等）         | Apple Vision `vision-ocr`，规则见上文「OCR 规则」                                                      |
| 全局 node 包                                | 用 `pnpm add -g` 显式装，别用 npm -g；Node 全局保持干净                                                    |
| **pnpm store**                           | `~/Library/pnpm/store/v11`（`pnpm store path` 确认），DSH 插件共用；`pnpm store prune` 可回收。旧 `~/.npm/_npx` 已随 nvm 删除                      |

## A10. 勿放回的项目环境文件

`~/Coding` 根不放 `pyproject.toml` / `uv.lock` / `uv.toml` / `.venv` / `.python-version` / `.nvmrc`。历史归档：`~/.local/.archive/uv-project-root-2026-11-06/`。Python 依赖只有一处：brew python 全局 site-packages。
