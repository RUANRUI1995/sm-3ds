#!/usr/bin/env python3
"""Draws the baked Chinese glyphs to a PNG, to look at them without a console.

  python tools/ui-font-zh/preview.py out.png     # all of them, 16 to a row

Reads source/ui_cjk_12.c (what gen.py wrote) and lays the glyphs out in the order of the
table, so a missing or broken one stands out. Needs Pillow.
"""
import os
import re
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'source', 'ui_cjk_12.c')


def read():
    text = open(SRC, encoding='utf-8').read()
    codes = [int(v, 16) for v in re.findall(r'0x([0-9A-F]{4}),', text.split('kUiCjkBits')[0])]
    bits_body = text.split('kUiCjkBits')[1]
    rows = [int(v, 16) for v in re.findall(r'0x([0-9A-F]{2})', bits_body)]
    return codes, [rows[i * 24:(i + 1) * 24] for i in range(len(codes))]


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else 'ui-cjk.png'
    codes, glyphs = read()
    scale, cols = 4, 16
    cell = 12 * scale + 4
    rows = (len(codes) + cols - 1) // cols
    img = Image.new('RGB', (cols * cell, rows * (cell + 10)), (16, 18, 28))
    px = img.load()
    for i, (cp, g) in enumerate(zip(codes, glyphs)):
        ox, oy = (i % cols) * cell, (i // cols) * (cell + 10)
        for r in range(12):
            v = g[r * 2] << 8 | g[r * 2 + 1]
            for c in range(12):
                if v & (0x8000 >> c):
                    for y in range(scale):
                        for x in range(scale):
                            px[ox + c * scale + x, oy + r * scale + y] = (230, 232, 240)
    img.save(out)
    print('%s: %d glyphs' % (out, len(codes)))


if __name__ == '__main__':
    main()
