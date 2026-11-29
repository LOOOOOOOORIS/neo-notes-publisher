# -*- coding: utf-8 -*-
"""生成 135 导入版：主 HTML 图片内嵌为 base64 + 体积压缩至 5MB 内

用法: python3 build_135.py 主排版.html 输出_135导入.html
规则:
- RGBA(透明 title 图) → PNG 内嵌，必须保留透明（暗色模式兼容）
- 其余 → JPEG；宽 >1100px 先降宽至 1100（LANCZOS）+ q80（135 限 5MB 的默认压缩）
- 完成后输出图片数与文件大小
"""
import re, sys, base64, io, os
from PIL import Image

MAX_W = 1100
Q_EMBED = 88   # 原图 ≤1100px 时
Q_SHRINK = 80  # 降宽后


def build(src, dst):
    src_dir = os.path.dirname(os.path.abspath(src))
    html = open(src, encoding="utf-8").read()
    stats = []

    def embed(m):
        path = m.group(1)
        if not os.path.isabs(path):
            path = os.path.join(src_dir, path)
        im = Image.open(path)
        if im.mode == "RGBA":
            buf = io.BytesIO()
            im.save(buf, "PNG", optimize=True)
            fmt = "png"
        else:
            im = im.convert("RGB")
            w, h = im.size
            if w > MAX_W:
                im = im.resize((MAX_W, round(h * MAX_W / w)), Image.LANCZOS)
                q = Q_SHRINK
            else:
                q = Q_EMBED
            buf = io.BytesIO()
            im.save(buf, "JPEG", quality=q, optimize=True)
            fmt = "jpeg"
        data = buf.getvalue()
        stats.append((os.path.basename(path), len(data)))
        return 'src="data:image/%s;base64,%s"' % (fmt, base64.b64encode(data).decode())

    html2 = re.sub(r'src="([^"]+\.png|[^"]+\.jpg|[^"]+\.jpeg)"', embed, html)
    open(dst, "w", encoding="utf-8").write(html2)

    total = sum(s for _, s in stats)
    print(f"图片 {len(stats)} 张, 合计 {total/1048576:.2f}MB")
    for name, s in stats:
        print(f"  {name:30s} {s/1024:6.0f}KB")
    print(f"文件: {dst} = {os.path.getsize(dst)/1048576:.2f}MB")
    if os.path.getsize(dst) > 5 * 1048576:
        print("⚠️ 超过 5MB，需降低 MAX_W 或质量")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
