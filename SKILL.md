---
name: neo-notes-publisher
description: Neo Notes 微信公众号每期排版生产的完整规范与工具链。当 Loris 提供新一期稿件（No0XX 目录 / docx）并要求排版、出三件套（主 HTML + 135 导入版 + 预览版）、做封面、生成章节标题图/引言卡/配图/Builder's Note/名片、改强调色或字号、压缩 135 导入版体积时使用本 skill。触发词：Neo Notes 排版、新一期、三件套、135导入、封面、标题图、引言卡、划重点。
agent_created: true
---

# Neo Notes Publisher

Neo Notes 公众号每期排版的一站式规范：字号、颜色、图片风格、划重点比例、文件大小等全部参数已固化，脚本是唯一执行入口，不要手写重实现。

## 工作流（新一期完整生产）

1. **建目录**：`No0XX_YYYYMMDD/`（稿件 Loris 预先放入），配图存 `配图/`
2. **读稿校对**：docx 提取全文，先校对错别字，疑点列给 Loris
3. **划重点标注**：按「强调比例」规划（见 references/spec.md §2），全文约 25–30 处；处理顺序 HL 全句 → 紫色全句 → 拆分句 → 常规
4. **生成标题图**：每章一张，`python3 scripts/make_title.py <编号> "<行1>" ["<行2>"] 输出.png`；单行 >13 字自动拆行；渲染后 ViewImage 检查
5. **生成引言卡**：`python3 scripts/make_quote.py 输出.png "<中文1>" ["<中文2>"] "<英文>"`；ViewImage 检查
6. **章节插图**：ImageGen 图生图（isometric 风格）→ `python3 scripts/remove_watermark.py <图>` 去水印 → 检查乱码文字
7. **组装 HTML**：按 spec.md §1–2 的边距与 span 样式串；组装后校验「空 18px span = 0」
8. **出三件套**：`python3 scripts/build_135.py 主文件.html 输出_135导入.html`（自动内嵌 + 压缩 ≤5MB）；预览版 = 主文件套 677px 容器
9. **封面**（如需）：按 spec.md §8
10. **交付提醒**：135 只认外链会丢 base64 图，提醒 Loris 走公众号后台复制粘贴（后台自动转存）

## 硬性参数（速查）

| 项 | 值 |
|---|---|
| 正文 | 16px #333 PingFangSC，两端对齐，行高 1.6 |
| 紫色强调 / 划重点底色 | 18px bold **#8b2869**（图与文字统一） |
| 划重点 | 18px bold 白字 #8b2869 底 |
| 标题图主色 | #8b2869，透明底，画布 2099×560 |
| 135 体积 | ≤5MB；JPEG >1100px → 1100px q80；透明 PNG 不压 |
| 引言卡 | 1080×460，中文 ≤2 行 60px，英文 34px |
| 期数行 | 正文与标题区都不出现，后台单独填 |

## 脚本

- `scripts/make_title.py` — 章节标题图（几何参数已校准，勿改）
- `scripts/make_quote.py` — 引言卡
- `scripts/remove_watermark.py` — AI 图水印去除（1536×1024 通用）
- `scripts/build_135.py` — 135 导入版生成 + 压缩 + 体积校验

## 完整规范

字号/颜色/边距/标题图几何/配图风格/名片/封面/三件套的全部细节与历史踩坑见 **references/spec.md**，生产前通读一遍；与本文件冲突时以 spec.md 为准。
