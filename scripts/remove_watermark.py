# -*- coding: utf-8 -*-
"""AI 生成图右下角「AI生成」水印去除（1536×1024 通用）

用法: python3 remove_watermark.py 图片路径 [图片路径 ...]
方法: 右下水印区用同行左侧干净条带均色填充 + GaussianBlur(4) 融合。
"""
import sys
from PIL import Image, ImageDraw, ImageFilter

Y0 = 945    # 水印区上界
X0 = 1380   # 水印区左界
SAMPLE_X = (1290, 1360)  # 取色条带


def clean(path):
    im = Image.open(path).convert("RGB")
    W, H = im.size
    sx = round(X0 * W / 1536)
    sy = round(Y0 * H / 1024)
    s0, s1 = round(SAMPLE_X[0] * W / 1536), round(SAMPLE_X[1] * W / 1536)
    region = im.crop((sx, sy, W, H))
    # 逐行取均色填充
    patch = Image.new("RGB", region.size)
    pd = ImageDraw.Draw(patch)
    for y in range(region.size[1]):
        row = [im.getpixel((x, sy + y)) for x in range(s0, s1)]
        avg = tuple(sum(c[i] for c in row) // len(row) for i in range(3))
        pd.line([(0, y), (region.size[0], y)], fill=avg)
    patch = patch.filter(ImageFilter.GaussianBlur(4))
    im.paste(patch, (sx, sy))
    im.save(path)
    print("cleaned", path)


if __name__ == "__main__":
    for p in sys.argv[1:]:
        clean(p)
