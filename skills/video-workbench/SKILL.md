---
name: video-workbench
description: 做自媒体视频（抖音/B站/YouTube）的 2026 最佳实践与 ~/Coding/视频 的项目制工作流：钩子写法、留存结构、节奏密度、字幕封面、配音转写工具链、HyperFrames 渲染。要出片或改脚本时读它。
---

# 视频工场 · 2026 自媒体实践

> 目录只有三个：`项目/`（每片一个文件夹）、`资源/`（审美/模板/素材）、`工具/`（脚本+引擎）。
> 细节见 `references/practices-2026.md`（平台差异与指标）、`references/project-layout.md`（项目模板与命令）。

## 一条片子的最小闭环

```
cp -R 项目/_模板 项目/<片名>      # 1. 开项目（brief.md + 脚本.md + 素材/ + out/）
# 2. 填 brief：平台 / 受众 / 一句话主张 / 钩子 / 时长 / 参考爆款
# 3. 写脚本：前 3 秒钩子 → 承诺 → 3~5 个信息增量 → 转折 → 收尾
python3 工具/配音.py 脚本.md -o out/voice.wav --instruct "语气自然，语速稍快"
python3 工具/转写.py out/voice.wav -o out/voice.json     # 字幕时间轴
# 4. 画面：pnpm dlx hyperframes@0.8.230 render（HTML/GSAP 直接出片）
# 5. 交付：项目/<片名>/out/成片.mp4 + 封面.png
```

## 七条硬规则（2026 大博主共识）

1. **前 3 秒定生死**（抖音）/ 前 15 秒（YouTube）：不自我介绍、不寒暄、不铺垫。开场直接给反常识断言、结果前置或数字冲击。
2. **一条只讲一件事**。长视频可以分章节，但主题必须单一。
3. **每 15–30 秒必须有一个信息增量或视觉变化**，否则留存断崖。
4. **字幕全程**（抖音必备）：一行 ≤14 字，关键词高亮，每 3–5 秒换行推进。
5. **口播语速 220–260 字/分钟**，比日常说话快；配音用 Qwen3-TTS 的 `--instruct` 控语气，别用默认平调。
6. **封面三要素**：人脸/主体特写 + 6–10 字大字 + 高对比配色；标题要有好奇心缺口，不写“关于XX的思考”。
7. **竖屏抖音 9:16 / 横屏 YouTube 16:9**，不要混用；同一内容可剪两版。

## 工具（本机，全离线）

| 用途 | 命令 |
|---|---|
| 配音（克隆+情感） | `python3 工具/配音.py "文本" -o out.wav --instruct "语气自然，语速稍快"` |
| 配音（从稿子） | `python3 工具/配音.py 脚本.md -o out.wav` |
| 转写/字幕时间轴 | `python3 工具/转写.py out.wav -o out.json` |
| 渲染（首选） | `pnpm dlx hyperframes@0.8.230 check && ... render --output out/成片.mp4` |
| 渲染（复杂合成） | `pnpm --package=@remotion/cli@4.0.539 dlx remotion render src/index.ts VideoV4 out.mp4` |
| Studio 预览 | `bash 工具/scripts/studio.sh`（:3001） |
| 三道门自检 | `node 工具/gate.mjs <片名> status` |

> 渲染环境的浏览器路径与版本由 `视频/AGENTS.md`（权威）+ `视频/工具/scripts/render-env.sh` 统一管理，渲染前先 `source 工具/scripts/render-env.sh`；浏览器已装到项目内 `工具/.local/browser/`，不再依赖 `~/.cache`。配音/转写已实测本地闭环，细节见 `视频/工具/README-语音.md`。

## 参考音

克隆自己的声音用 `资源/素材/my-voice-ref.wav`（3–10 秒干净单人）。换声音：`--ref 别的.wav`。