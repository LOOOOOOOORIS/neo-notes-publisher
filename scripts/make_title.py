# -*- coding: utf-8 -*-
"""Neo Notes 章节标题图渲染器（透明底 RGBA，#8b2869）

用法:
    python3 make_title.py 01 "标题第一行" [第二行] 输出路径
    python3 make_title.py END "写在最后" 输出路径        # 无编号章节

几何参数为 #019/#020 实测校准值，勿随意改动。
渲染后务必 ViewImage 检查：行距、编号与标题无重叠、单行 ≤13 字。
"""
import sys
from PIL import Image, ImageDraw, ImageFont

CANVAS = (2099, 560)          # 699.77×186.63 @3x
COLOR = (139, 40, 105, 255)   # #8b2869
HL_Y, HL_W = 365, 9           # 横线中心 y / 宽
VL1_X, VL2_X = 519, 1838      # 竖线：顶→横线 / 横线→底
DOT_R = 24.6                  # 交点圆点
NUM_SIZE = 151.57 * 3         # 大编号字号（Alimama ShuHeiTi Bold）
NUM_BASELINE_Y = 383          # 编号墨迹底
NUM_X = -44.95 * 3            # 数字编号起点（第一个数字一半在画面外）
TITLE_SIZE = 36 * 3           # 标题字号（PuHuiTi 2.0 95 ExtraBold）
TITLE_X_NUM = 200.32 * 3      # 数字编号时的标题起点
LINE_TOPS = [211, 418]        # 第一/二行墨迹顶（第二行在横线下方）
LS_EM = -0.05                 # letter-spacing

F_NUM = "/Users/edy/Library/Fonts/AlimamaShuHeiTi-Bold.ttf"
F_TITLE = "/Users/edy/Library/Fonts/AlibabaPuHuiTi-2-95-ExtraBold.ttf"


def make_title(num, lines, out):
    if isinstance(lines, str):
        lines = [lines]
    W, H = CANVAS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    d.line([(0, HL_Y), (W, HL_Y)], fill=COLOR, width=HL_W)
    d.line([(VL1_X, 0), (VL1_X, HL_Y)], fill=COLOR, width=4)
    d.line([(VL2_X, HL_Y), (VL2_X, H)], fill=COLOR, width=4)
    r = round(DOT_R)
    for cx, cy in [(VL1_X, HL_Y), (VL2_X, HL_Y)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=COLOR)

    # 大编号（墨迹底对齐 NUM_BASELINE_Y）
    f_num = ImageFont.truetype(F_NUM, round(NUM_SIZE))
    nb = d.textbbox((0, 0), num, font=f_num)
    d.text((NUM_X, NUM_BASELINE_Y - nb[3]), num, font=f_num, fill=COLOR)

    # 标题起点：数字编号用固定 x；非数字（END 等）= 编号右缘 + 0.12em×编号字号
    if num.isdigit():
        tx = TITLE_X_NUM
    else:
        tx = NUM_X + nb[2] + 0.12 * NUM_SIZE

    f_t = ImageFont.truetype(F_TITLE, round(TITLE_SIZE))
    ls = LS_EM * TITLE_SIZE
    for i, line in enumerate(lines[:2]):
        y_top = LINE_TOPS[i]
        bb = d.textbbox((0, 0), line, font=f_t)
        d.text((tx, y_top - bb[1]), line, font=f_t, fill=COLOR)
    img.save(out)
    print("saved", out, img.size)


if __name__ == "__main__":
    args = sys.argv[1:]
    num, out = args[0], args[-1]
    lines = args[1:-1]
    if len(lines) == 1 and len(lines[0]) > 13:
        # 自动拆行：尽量对半拆
        s = lines[0]
        mid = (len(s) + 1) // 2
        lines = [s[:mid], s[mid:]]
        print("auto-wrapped:", lines)
    make_title(num, lines, out)
