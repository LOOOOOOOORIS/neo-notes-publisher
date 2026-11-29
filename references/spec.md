# Neo Notes 排版规范（完整版）

> 2026-11-29 定稿，来源 #016 模版 + #017~#020 四期实战校准。参数均已实测，改动需 Loris 确认。

## 1. 页面结构（自上而下）

1. **固定 logo 横幅**（1080×161，期期不变）
2. **引言卡**（每期换金句，用 `scripts/make_quote.py` 生成）
   - 双图间无缝隙：两个 p 均 `margin:0; line-height:0`
3. **章节标题图**（每章一张，透明底，用 `scripts/make_title.py` 生成）
4. **章节主题插图**（1024×1024，插在标题卡后）
5. 重复 3–4 至 END 章
6. **Builder's Note 总结卡**（内容做进图里，图后直接接名片不放文本）
7. **固定名片图**（footer_card_purple.png，每期换主题插画）
   - 双图间无缝隙；末图后不留边距

### 图片边距规范（HTML）

| 图 | max-width | margin |
|---|---|---|
| opening 双图 | 100% | 0（无缝隙） |
| title | 80% | 2em 0 0.5em |
| 章节配图 | 80% | 1.5em 0 |
| Builder's Note | 100% | 2em 0 0 |
| 名片 | 100% | 0 |

## 2. 正文排版

- 16px #333333 PingFangSC，两端对齐，行高 1.6
- 常规加粗：16px #333 bold
- 紫色强调：**18px bold #8b2869**（2026-11-29 起，与 title 图同色；旧值 #521680 已弃用）
- 划重点：**18px bold 白字 #8b2869 底**
- hr：1px rgba(0,0,0,0.1) + scale(1,0.5)
- 列表：disc，padding-left 30px
- 正文不出现标题/副题/期数行（公众号后台单独填）

### 强调比例（Loris 认可的节奏）

- 每章 1–3 处划重点（紫底白字，给「金句/结论」）
- 每章 1–2 处紫色加粗（给「关键概念」）
- 全文合计约 25–30 处；处理顺序：HL 全句匹配 → 紫色全句 → 特殊拆分句 → 常规

### span 样式串（组装用）

```
NORM   color:#333333;font-size:16px;font-family:PingFangSC-Regular;
PURPLE color:#8b2869;font-size:18px;font-family:PingFangSC-Regular;font-weight:bold;
HL     color:#ffffff;font-size:18px;font-family:PingFangSC-Regular;font-weight:bold;background-color:#8b2869;
```

⚠️ 组装后必须校验「空 18px span = 0」（p_mix 空 pre/post 参数曾致文字掉错 span）。

## 3. 标题图几何（scripts/make_title.py 已内置）

- 画布 2099×560（699.77×186.63 @3x），透明 RGBA，主色 #8b2869
- 横线 y=365 宽 9px 贯穿全宽；竖线 x=519（顶→横线）、x=1838（横线→底）宽 4px
- 交点圆点 r≈24.6
- 编号：Alimama ShuHeiTi Bold 151.57px×3，墨迹底 y=383，起点 x=-44.95×3
- 标题：PuHuiTi 2.0 95 ExtraBold 36px×3，letter-spacing -0.05em，x=601
  - 数字编号用固定起点；END 等非数字编号：起点 = 编号右缘 + 0.12em×编号字号
  - 单行 ≤13 字；两行时墨迹顶 y=211 / y=418（第二行在横线下方，勿用 340）
- 渲染后 ViewImage 检查重叠

## 4. 配图（章节插图）

- **风格（2026-11-29 Loris 定稿统一）**：复古米纸底描线平涂漫画风——米色纸纹背景 + 复古低饱和色（米黄/橄榄绿/灰蓝/暖棕）+ 墨线描边平涂 + 胶片颗粒；Neo 本人入画（卷发圆框眼镜 + 深西装黑高领），参考 No020 ch1_椰子水.png / ch2_三种生意.png / ch_END_道路.png
- ⚠️ 不是霓虹 isometric 风格（旧记录已废弃，勿再使用）
- ImageGen 图生图（参考 #020 配图，input_fidelity high），prompt 强调 "SAME recurring character" + "STRICT: no text, BLANK labels"
- 生成后 `scripts/remove_watermark.py` 去水印；检查画面内文字是否乱码（乱码则重生成）

## 5. 引言卡参数（scripts/make_quote.py 已内置）

- 1080×460，底渐变 rgb(38,6,20)→rgb(65,9,33)
- 金线 (200,160,80)；中文 60px (240,220,190) 最多两行；英文 34px (180,150,120)

## 6. Builder's Note 卡

- v2 细节版式：玻璃拟态卡片 + 编号徽章 + 霓虹小图标 + 菱形分隔 + 结尾金句引号
- 画布 1080×2620；底部等距网络场景元素呼应当期主题（不必固定）
- 内容做进图里，HTML 图后直接接名片

## 7. 名片（footer_card_purple.png 2134×3195）

- 照片区：x 823–2055、y 301–2048（1232×1747，无边框直角）
- 插画每期换当期主题：1536×1024 中裁 722 宽竖幅（人物中心 x≈765，cx0=765-cw//2），天然避开水印 x≥1447
- 背景重映射掩码（换色调用）：`mask = (r>g*2.2) & (r<160) & (b<120) & (g<90)`，按 r/55 亮度缩放目标基色
- 当前底色 B4：顶 rgb(70,7,39) → 底 rgb(50,5,47)

## 8. 封面（1880×800 模版）

- 右下插画区 (1183,223)-(1880,800)；期数框 (1392,74)-(1667,159)
- 插画风格：描线平涂漫画（参考 插画Bio.png）+ 真人相似度（真人照片3视图.jpg）；不要 Q 版
- 裁切时切掉 AI 水印（y>940 区域，按 697:577 裁 1024 中部）
- 期数：Helvetica Neue Bold（HelveticaNeue.ttc index=1），按框宽校准字号（#019→124px），色 #111
- 色调：米纸暖调（模版重映射：浅紫 b-g≥10 → +21/+26/-23；浅灰 r>205 → +8/+4/-6）
- ⚠️ 采样背景色勿落在文字上；期数框扫描 y 范围给足

## 9. 交付三件套

| 文件 | 说明 |
|---|---|
| `No0XX_排版.html` | 主文件，纯 section 内联样式，粘公众号后台用 |
| `No0XX_排版_135导入.html` | 图片 base64 内嵌（`scripts/build_135.py`），≤5MB |
| `No0XX_排版_预览.html` | 677px 容器预览，勿导入 |

- 135 版压缩默认参数：JPEG >1100px 降宽 1100 + q80；title 透明 PNG 不动
- ⚠️ 135 只认外链、过滤 base64，导入会丢图——交付时提醒 Loris 走公众号后台直接复制粘贴（后台会自动转存 base64 图）

## 10. 目录与资产

- 产出目录：`No0XX_YYYYMMDD/`，稿件由 Loris 预先放入；配图存 `配图/` 子目录
- 字体（本机 ~/Library/Fonts）：AlimamaShuHeiTi-Bold.ttf、AlibabaPuHuiTi-2-95-ExtraBold.ttf、-55-Regular、-45-Light
- 标题 SVG 模版：工作区根目录 `标题模版.svg`（viewBox 699.77×186.63）
- 封面模版：`封面模版-0X.png`；Neo 形象基准：插画Bio.png + 真人照片3视图.jpg
- 配色体系：品牌紫已统一为 #8b2869（图与文字同色）+ 深酒红/黑棕版式图底 + 霓虹紫蓝金点缀
