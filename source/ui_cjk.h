// 12x12 Chinese glyphs for the bottom-screen UI, cut out of a pixel font by
// tools/ui-font-zh/gen.py. The bottom screen has no wrapping and no text layout of its own, so
// a Chinese glyph is simply one cell of 12x12 drawn where a Latin character is 5x7: the text
// functions in ui_draw.c pick this table when a code point has no 5x7 glyph.
#pragma once

#include <stdint.h>

enum {
  kUiCjkW = 12,        // pixels
  kUiCjkH = 12,
  kUiCjkAdvance = 12,  // pixels per character, one cell
  // Rows the cell is drawn above the 5x7 font's first row. A row is 12 pixels tall and the
  // cell 12x12, so the two are drawn from the same top edge: shifting it up would put it into
  // the row above.
  kUiCjkTop = 0,
};

extern const int kUiCjkCount;
extern const uint32_t kUiCjkCode[];                  // sorted, for the binary search
extern const uint8_t kUiCjkBits[][kUiCjkH * 2];      // 12 rows, 2 bytes a row, bit 15 leftmost

// The glyph of `cp` (kUiCjkH * 2 bytes), NULL when this font does not have it.
const uint8_t *UiCjk_Glyph(uint32_t cp);
