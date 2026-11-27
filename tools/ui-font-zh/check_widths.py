#!/usr/bin/env python3
"""Checks that a translation fits where the English it replaces is drawn.

The bottom screen does not wrap: a label is drawn from one x to the next, so a translation
wider than the English runs into what follows it (or off the panel). Chinese is drawn at
12 px a character against the Latin font's 6, so a translation has to be about half the
length of the English to be as wide.

  python tools/ui-font-zh/check_widths.py [zh]     # a language code, default zh

Exits non-zero when a string is wider than the English one.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def latin_w(s):
    return 6 * len(s)


def ui_w(s):
    """Width in pixels with the 12x12 Chinese cells and the 5x7 Latin ones."""
    w = 0
    for ch in s:
        w += 12 if ord(ch) > 0x7F else 6
    return w


def read(path):
    entries = {}
    section = None
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            if line.startswith('['):
                section = line.strip('[]')
                continue
            if '=' in line:
                k, v = line.split('=', 1)
                entries.setdefault(section, {})[k.strip()] = v.strip()
    return entries


def main():
    code = sys.argv[1] if len(sys.argv) > 1 else 'zh'
    tr = read(os.path.join(ROOT, 'romfs', 'lang', '%s.txt' % code))
    over = 0
    for section, items in tr.items():
        for key, value in items.items():
            if section == 'language':
                continue
            en, zh = latin_w(key), ui_w(value)
            if section == 'ui' and zh > en:
                over += 1
                print('%-9s %3d > %3d  %s  =>  %s' % (section, zh, en, key, value))
    print('%d lines wider than their English' % over)
    return 1 if over else 0


if __name__ == '__main__':
    sys.exit(main())
