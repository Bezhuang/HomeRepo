# 踩坑与解法

> 按需读：只查和当前任务相关的分支。每行 = 症状 → 原因 → 解法。

| 症状 | 原因 | 解法 |
|---|---|---|
| `pnpm dlx @remotion/cli` 报 `ERR_PNPM_DLX_MULTIPLE_BINS` | 包有多个 bin，dlx 无法选 | `pnpm --package=@remotion/cli@<ver> dlx remotion` |
| python-docx 的 `para.text` 读不到修订插入文字 | `w:ins` 不在普通段落文本里 | 读合同/公文先查 `w:ins`，再走 XML 或接受修订 |
| 微信消息发错会话或没落地 | 键盘事件与面板渲染不同步 | 键盘发送（evt + Return）；发前 chatgrab 核 `title_img`；永不窗口全屏，虚拟屏用完 `wx.py close` |
| 家庭群称呼出错 | 凭记忆猜叫法 | 只按 `PEOPLE.md` 第 0 节固定叫法，发送前扫称谓表（具体称呼不在此） |
| 锁屏后自动化全线停摆 | loginwindow 独立安全上下文，外部事件打不进去 | 别写解锁脚本；用 `keepawake.sh on` / caffeinate 防锁 |
| LibreOffice 内置 Python 外部调用被 SIGKILL | AMFI 限制 | 统一走 `lo` |
| DSH 单次 MCP 调用 60s 超时，长任务被取消 | 本地生图 90~180s > 超时 | 长任务走 CLI；MCP 只做 status/info |
| 微信虚拟屏 screencapture 失败后脚本挂死数分钟 | 回落 recgrab→ffmpeg | 真机测试先确认快路径可用 |
| 微信会话列表点错人 | 滚动惯性导致坐标差 64pt | 截图前等两帧一致；看图选行 |
| 微信 4.x 最小化后窗口从 AX 列表消失 | 系统行为变化 | ensure 前 `open -b` 重开 |
| 多个单页工具合成一个 HTML 后整段失效 | 替换锚点命中前一应用 JS；重复 id | 按各自 IIFE 专属函数锚点定位，重复 id 用容器 querySelector |
| PTC/run_code 报 `Expected ident` / `Identifier already declared` | 语法解析错误（代码未执行）：顶层 let/const 跨调用保留、对象里写 `=`、全角标点、enum/namespace/顶层 return、import 路径空格 | 只查写法不查逻辑，报错处逐字符核对；临时变量包块 |
| `npx skills add` 走 GitHub 报 `TLS connect error` | 只 export `all_proxy` 影响 git clone | 用 `http_proxy`/`https_proxy`（含大写）；全局装落 `~/.agents/skills`，`-g -y --skill '*'` 免交互 |
| run_code 生成大段文本被截断 | 手工拼 `\n` 的字符串遇单引号/反斜杠/heredoc 断裂 | 用反引号模板整体写；变量名加长前缀避免重复 |
| bash 3.2 里 `$VAR中文` 变量名吞字节 | 解析器把中文首字节并入变量名 | 一律写 `${VAR}中文` |
| 单页手机布局按桌面视口截图不准 | UA/视口未切换 | CDP `Emulation.setDeviceMetricsOverride` 设 W/H |
| 识图没有本地兜底 | 本地小模型已删 | 纯文字 `vision-ocr`，版面/语义交多模态大模型 |
| Guitar Pro 读写方案反复失败 | 旧 Rust crate 路径不通 | PyGuitarPro：pip 名 `PyGuitarPro`，导入 `guitarpro`，`parse`/`write` 读写 gp3-gp5 |
| 配音/转写找不到入口 | 旧工具已删 | 走 `视频/工具/配音.py`（Qwen3-TTS，必须 `--ref`）与 `转写.py`（Qwen3-ASR），缓存 `~/.cache/modelscope`；edge-tts 仅云端兜底 |
| dsh-connect-workbuddy 报 `Turing SDK device token request timed out` | SDK 向 dispatch 主队列 dispatch_sync，Node/ELECTRON_RUN_AS_NODE 不排水；真实值档在 macOS 已禁用 | 保持默认虚拟值档；`deviceSdkEnabled=false` 免后台白等；细节见插件 native/turing-sdk/README.md |
