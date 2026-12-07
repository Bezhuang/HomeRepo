# 项目制结构（2026-11-18 起）

```
视频/
├── 项目/                 # 每片一个文件夹，自包含
│   ├── _模板/            # 开新片复制它
│   └── <片名>/
│       ├── brief.md      # 平台/受众/主张/钩子/时长/参考爆款
│       ├── 脚本.md       # 逐字稿，含 [停顿][轻笑] 标记
│       ├── 素材/         # 本片用到的图/视频/音频
│       └── out/          # 成片.mp4、封面.png、字幕.srt
├── 资源/                 # 跨片共用
│   ├── 审美/             # 风格基准帧 + 规定
│   ├── 模板/             # 主题 json、字幕条、SFX 清单
│   └── 素材/             # 通用素材、参考音 my-voice-ref.wav
└── 工具/
    ├── 配音.py / 转写.py  # Qwen3-TTS / Qwen3-ASR（本地 MLX）
    ├── gate.mjs           # 三道门状态机（读写 项目/<片名>/state.json）
    ├── scripts/studio.sh  # Remotion Studio :3001
    └── remotion/          # Remotion 引擎（不装 node_modules）
```

## 常用命令

```bash
cd ~/Coding/视频
cp -R 项目/_模板 项目/2026-11-<片名>
python3 工具/配音.py 项目/<片名>/脚本.md -o 项目/<片名>/out/voice.wav
python3 工具/转写.py 项目/<片名>/out/voice.wav -o 项目/<片名>/out/voice.json
node 工具/gate.mjs <片名> status
bash 工具/scripts/studio.sh
```

## 注意

- 成片只有一个真源：`项目/<片名>/out/成片.mp4`，不复制到别处。
- `工具/gate.mjs` 依赖 `工具/` 的上一级是视频根目录——**不要移动 gate.mjs**。
- 素材/审美只在 `资源/` 里改，项目内只放本片副本。