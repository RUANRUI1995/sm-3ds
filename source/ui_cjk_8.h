// 8x8 Chinese glyphs for the game's own 8 px text, cut out of a pixel font by
// tools/ui-font-zh/gen.py. The game writes its 8 px letters one per tile, so a Chinese character
// here is one tile too: same room, same line, nothing on the screen has to move.
#pragma once

#include <stdint.h>

enum {
  kUiCjk8W = 8,        // pixels
  kUiCjk8H = 8,
  kUiCjk8Advance = 8,  // pixels per character, one cell
};

extern const int kUiCjk8Count;
extern const uint32_t kUiCjk8Code[];                 // sorted, for the binary search
extern const uint8_t kUiCjk8Bits[][kUiCjk8H];        // 8 rows, 1 byte a row, bit 7 leftmost

// The glyph of `cp` (kUiCjk8H bytes), NULL when this font does not have it.
const uint8_t *UiCjk8_Glyph(uint32_t cp);
