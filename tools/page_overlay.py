"""整页 1 倍图叠切分框：原图 + products/1/row_segment 的格框（quad_page，右上原点，x→W−1−x 镜像）。
用法：python3 tools/page_overlay.py 2,25,113 --out 目录
每列用不同颜色，格号标在框左上；夹注 a/b 用虚线感的细框。"""
import argparse, json, os
from PIL import Image, ImageDraw, ImageFont
ap = argparse.ArgumentParser(); ap.add_argument("pages"); ap.add_argument("--out", required=True)
ap.add_argument("--products", default="products/1"); ap.add_argument("--raw", default="data_full/01")
a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
font = ImageFont.truetype("/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc", 22)
COL = [(220, 30, 30), (30, 90, 220), (20, 150, 60), (200, 120, 0), (150, 40, 180)]
for p in [int(x) for x in a.pages.split(",")]:
    im = Image.open(f"{a.raw}/{p}.png").convert("RGB"); W, H = im.size; dr = ImageDraw.Draw(im)
    d = json.load(open(f"{a.products}/row_segment/p{p:04d}.json"))["cells"]
    for ci, col in enumerate(d["columns"], 1):
        k = COL[ci % len(COL)]
        for c in col["cells"]:
            xs = [W - 1 - q[0] for q in c["quad_page"]]; ys = [q[1] for q in c["quad_page"]]
            box = (min(xs), min(ys), max(xs), max(ys)); dr.rectangle(box, outline=k, width=3)
            dr.text((box[0] + 3, box[1] + 1), f"{ci}.{c['slot']}{c.get('sub') or ''}", fill=k, font=font)
    im.save(f"{a.out}/p{p:04d}_切分框.png"); print(p, im.size)
