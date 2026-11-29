# neo-notes-publisher

Neo Notes 微信公众号排版生产规范与工具链（WorkBuddy Skill）。

## 安装

复制整个目录到 WorkBuddy 技能目录：

```bash
cp -r neo-notes-publisher ~/.workbuddy/skills/
```

## 内容

- `SKILL.md` — 工作流 10 步 + 硬性参数速查（字号/颜色/图片风格/划重点比例/体积限制）
- `references/spec.md` — 完整排版规范 10 节（页面结构、正文排版、标题图几何、配图风格、名片、封面、三件套交付）
- `scripts/`
  - `make_title.py` — 章节标题图渲染（透明底 RGBA，#8b2869，几何参数已实测校准）
  - `make_quote.py` — 引言卡生成（1080×460，深酒红渐变底 + 金句）
  - `remove_watermark.py` — AI 生成图右下角水印去除（1536×1024 通用）
  - `build_135.py` — 135 编辑器导入版生成：图片 base64 内嵌 + 压缩至 5MB 内

## 依赖

- Python 3 + Pillow
- 字体（脚本内按 macOS 本机路径引用，可按需修改）：
  - AlimamaShuHeiTi-Bold.ttf（标题编号）
  - AlibabaPuHuiTi 2.0 系列（标题/正文渲染）
