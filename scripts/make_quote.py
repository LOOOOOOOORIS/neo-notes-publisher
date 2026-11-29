# -*- coding: utf-8 -*-
"""引言卡生成器（开头第二张图，每期换金句）

用法: python3 make_quote.py 输出路径 "中文句1" ["中文句2"] "英文句"
示例:
    python3 make_quote.py quote.png "创业真正的起点，" "不是你发现了什么，而是你发现了什么。" "Start from what you discover."
中文最多 2 行（每行 ≤16 字），英文 1 行。生成后 ViewImage 检查。
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 460
GOLD = (200, 160, 80)
CN = (240, 220, 190)
EN = (180, 150, 120)
GRAD_TOP, GRAD_BOT = (38, 6, 20), (65, 9, 33)

F_CN = "/Users/edy/Library/Fonts/AlibabaPuHuiTi-2-55-Regular.ttf"
F_EN = "/Users/edy/Library/Fonts/AlibabaPuHuiTi-2-45-Light.ttf"


def make(out, cn_lines, en):
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        t = y / (H - 1)
        c = tuple(round(GRAD_TOP[i] + (GRAD_BOT[i] - GRAD_TOP[i]) * t) for i in range(3))
        for x in range(W):
            px[x, y] = c
    d = ImageDraw.Draw(img)
    f_cn = ImageFont.truetype(F_CN, 60)
    f_en = ImageFont.truetype(F_EN, 34)

    def center(y, text, font, color):
        bb = d.textbbox((0, 0), text, font=font)
        d.text(((W - (bb[2] - bb[0])) / 2 - bb[0], y), text, font=font, fill=color)

    d.line([(450, 70), (630, 70)], fill=GOLD, width=3)
    d.line([(450, 392), (630, 392)], fill=GOLD, width=3)

    ys = [105, 190] if len(cn_lines) == 2 else [148]
    for y, line in zip(ys, cn_lines):
        center(y, line, f_cn, CN)
    center(295, en, f_en, EN)
    img.save(out)
    print("saved", out, img.size)


if __name__ == "__main__":
    out = sys.argv[1]
    rest = sys.argv[2:]
    # 最后一个参数是英文句
    en = rest[-1]
    cn = rest[:-1]
    make(out, cn, en)
