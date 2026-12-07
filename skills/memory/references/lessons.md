# 踩坑与解法

> 按需读：只查和当前任务相关的条目。

- `@remotion/cli` 有多个 bin，`pnpm dlx` 会报 ERR_PNPM_DLX_MULTIPLE_BINS，必须 `pnpm --package=@remotion/cli@<ver> dlx remotion`。
- python-docx 的 para.text 不含 w:ins 修订文字：读合同/公文先查 w:ins。
- 微信发送用键盘（evt + Return），发前必须 chatgrab 确认渲染；永不窗口全屏，虚拟屏操作完最小化+断屏。
- 家庭群只用以 `PEOPLE.md` 第 0 节为准的固定叫法（具体称呼不在此记录），发前必扫称呼表。
- 锁屏无法自解锁，别写解锁脚本；用 keepawake.sh on 防锁。
- LibreOffice 内置 Python 不可外部调用（AMFI SIGKILL），统一走 lo。
- DSH 单次 MCP 调用 60s 超时：本地生图（90~180s）走 CLI 不走 MCP。
- kokon-mcp 只能用 `npx -y kokon-mcp`（SEA 版 MAP_JIT 失败）；API output_path 限输出目录、edit images 要绝对路径。
- 微信脚本在虚拟屏 screencapture 失败会回落 recgrab→ffmpeg 挂死数分钟：真机测试先确认快路径。
- 微信会话列表滚动有惯性：截图前要等两帧一致，否则行坐标差 64pt 点错人。
- 微信 4.x 最小化后窗口从 AX 列表消失：ensure 前需 `open -b` 重开。
- 多个单页工具合成一个 HTML：脚本在 body 末尾，「某容器之后」的替换锚点会命中前面应用的 JS；按各自 IIFE 的专属函数锚点定位，重复 id 用容器 querySelector 解决。
- PTC/run_code 报 `Expected ident` / `Identifier already declared`：语法解析错误（代码没执行），非逻辑/环境问题。原因：①顶层 const/let 跨调用保留，重复声明→换变量名或复用赋值；②对象里写 `=` 而非 `:`；③混入全角标点（中文引号/分号/逗号/括号）；④用了 enum/namespace/参数属性/顶层 return；⑤import 路径带空格没加引号。只查写法不查逻辑，报错处逐字符核对。
- `npx skills add`（如 GoogleChrome/modern-web-guidance）走 GitHub：只 export `all_proxy` 会让内部 git clone 报 `TLS connect error`；改用 `http_proxy`/`https_proxy`（+大写）即正常。全局装落 `~/.agents/skills`，加 `-g -y --skill '*'` 免交互装全部。
- run_code 里生成大段文本（脚本/配置）：用反引号模板字符串整体写，别手工拼 `\n` 转义的普通字符串——内容里的单引号/反斜杠/heredoc 会截断 JS 字符串报 `Expected ident`；变量名统一加长前缀（ans/td/r 太易重复）。
- 本机识图小模型已删（2026-11-21 核实 LM Studio.app / ~/.lmstudio 均无、5987 不通，qwen3.5-2b 作废）：识图=vision-ocr 认字 + 多模态大模型看图，没有本地兜底。
- Guitar Pro 链路改为 PyGuitarPro（用户 2026-11-21 解禁、已 pip 装）：pip 包名 PyGuitarPro，**导入名 `guitarpro`**，`guitarpro.parse(path)` 读 / `guitarpro.write(song,path)` 写 gp3-gp5；原 Rust scorelib/guitarpro crate 方案作废。
- VoiceStudio 已删，但本地 ASR/TTS 没删：走 `视频/工具/配音.py`（Qwen3-TTS-12Hz-0.6B-Base-8bit MLX 本地克隆+情感，必须 --ref）和 `转写.py`（Qwen3-ASR-0.6B-4bit MLX），模型缓存在 ~/.cache/modelscope，2026-11-21 实测 TTS→ASR 闭环可用、无需 Rust；edge-tts 仅云端兜底。细节见 视频/工具/README-语音.md。
- ~/.zcode 已卸载删除：属地红线只剩 ~/.agents/skills/；文档中所有 zcode 引用已清。
- dsh-connect-workbuddy 的 `Turing SDK device token request timed out`（macOS）不是故障、别修：SDK 向 dispatch 主队列 dispatch_sync，纯 Node/ELECTRON_RUN_AS_NODE 不排水必超时（实测 12.6s），且真实值档在 macOS 已禁用、外部 token 文件只服务虚拟值档。保持默认虚拟值档；`deviceSdkEnabled` 设 false 免后台反复起子进程白等。详情见插件 native/turing-sdk/README.md。
