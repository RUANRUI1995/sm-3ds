# sm-3ds

## 中文说明（本 Fork）

本仓库是 [tinaut1986/sm-3ds](https://github.com/tinaut1986/sm-3ds) 的中文化 fork，端口本身**只认官方零售 ROM**（Super Metroid (Japan, USA)）。

**游戏画面（上屏）不做汉化**，显示什么语言完全取决于你放入的 ROM——端口不翻译游戏内对白，也不覆盖上屏内容。端口负责的是**下屏中文界面**：状态、地图、即时存档、成就、选项等标签页提供中文。

这个 fork 不接受 aGuGu 汉化 ROM：反编译端口只执行上游 C 代码，不执行 ROM 内的 65816 补丁代码，因此那套汉化的字形和拼字例程无法复现，强行接入只会得到破碎的文字。下屏中文是完整可用的替代。

**版本规则**：仅当上游发布新版本 tag 时才发布 `vX.Y.Zc`（上游版本 + `c`）；上游只有普通提交时只合并、不发版。发布说明用英文——3DS 下屏控制台的 5×7 点阵字库没有 CJK 字形，中文会显示为空白。

---

![Super Metroid 3DS Widescreen Gameplay](screenshots/gameplay_wide.png)

A native Nintendo 3DS port of **Super Metroid**, built on
[snesrev's C reimplementation](https://github.com/snesrev/sm) and
[CharlesAverill's 3DS port](https://github.com/CharlesAverill/sm-3ds).
Features **full stereoscopic 3D with per-layer depth** and **widescreen gameplay (400x240)**.

**The ROM is not included.** You need your own copy of Super Metroid.

This fork publishes the **Chinese** build of the port: its tags carry the upstream release
plus a `c` (`v1.0.10c` is upstream v1.0.10 with the Chinese work on top), and the bottom
screen is translated. It runs the retail ROM only. The aGuGu translation is no longer
accepted: a decompiled port executes the game's own code, and that patch assembles half its
menus with routines it added, which exist in no decompilation -- the pictures it redrew came
through, the words its code composed arrived in pieces. The bottom screen carries the
Chinese instead.

---

## Status & Features (v1.0.0)

**The whole game can be played from start to finish on the console**: players have finished it on this port.

- **Stereoscopic 3D:** True per-layer depth using the 3DS parallax barrier hardware. Runs at a rock-solid **60 fps on New 3DS** and **60 fps in gameplay on Old 3DS / 2DS**.
- **Widescreen Mode (VIEW: WIDE):** Expands the playfield laterally to 336 px, filling the native 5:3 400x240 top screen of the 3DS while keeping enemies and projectiles alive in the extended margins. Original 4:3 (256x224) aspect ratio is also selectable (`VIEW: ORIGINAL`). OPTIONS -> SCREEN -> HUD SPREAD moves the HUD's energy and minimap towards the screen's corners (a bar, 0 % keeps it as in the original).
- **Volume (OPTIONS -> SOUND):** VOLUME raises the game's sound up to 400 % on top of the console's slider (200 % by default; loud peaks are softened, not clipped), and MUSIC and EFFECTS set each one's share, 100 % being the original's mix.
- **Modern Controls Scheme:** Play with modern ergonomics (B runs, L aims diagonally, R + X / Y / B fires missiles / super missiles / grapple / X-ray, Y rolls into morph ball) or choose the classic SNES button layout. Every button can be remapped; on a New 3DS a weapon can go on ZL or ZR.
- **Play aids:** skip the intro (to Ceres station, or straight to planet Zebes), the automatic bomb jump, and the charge beam pulling in health and ammo drops (optional).
- **Touchscreen Bottom UI:**
  - **Status Tab:** Real-time energy, reserve tanks (AUTO / MANUAL), touch weapon selection, and **long-press to equip / unequip items and beams** directly without entering the pause menu. Includes a dedicated "?" help window.
  - **Map Tab:** Detailed vector map with room outlines, zoom levels (1X, 2X, 3X), doors, map stations, and an **item tracker window** counting items found per area (with optional SPOILERS mode).
  - **Save States Tab:** Unlimited save states with in-game screenshot thumbnails, gameplay stats (time, energy, missiles, area), and color marks.
  - **RetroAchievements Tab:** Full RetroAchievements support (softcore) with achievement cards, progress tracking, and on-screen popups (customizable to top or bottom screen).
  - **Options Tab:** grouped by topic (general, screen, play, updates), scrolling, with a description of each setting at the bottom: language, audio, spoilers, display modes (Pixel Perfect / Scaled), view modes (Original / WIDE), HUD, FPS counter, frame pacing (AUTO, LOCK 30, NO SKIP), controls scheme and play aids, updates. A New 3DS always runs in its 804 MHz mode.
- **Self-Updater:** Check and install the latest updates directly from the console (OPTIONS -> UPDATES), complete with version notes. Both the installed CIA and the Homebrew Launcher `.3dsx` update themselves.
- **Multilingual Support:** English, Spanish, Catalan, French, Portuguese, Chinese, and Japanese. Custom translations can also be loaded from the SD card (`lang/` folder).
- **Sound:** Authentic emulated SNES SPC700 sound chip playback.

---

## Screenshots

| Widescreen Gameplay (Top Screen) | Status & Item Equipment (Bottom Screen) |
|:---:|:---:|
| ![Gameplay Wide](screenshots/gameplay_wide.png) | ![Status Tab](screenshots/bottom_status.png) |

| Interactive Map & Tracker | Collected Items Tracker (SPOILERS Mode) |
|:---:|:---:|
| ![Map Tab](screenshots/bottom_map.png) | ![Items Tracker](screenshots/bottom_items_tracker.png) |

| Save States List | Save State Detail & Load Window |
|:---:|:---:|
| ![Save States](screenshots/bottom_states.png) | ![Save State Load](screenshots/bottom_state_load.png) |

| RetroAchievements | Options & Display Settings |
|:---:|:---:|
| ![Achievements](screenshots/bottom_achievements.png) | ![Options Tab](screenshots/bottom_options.png) |

| Status Touch Help Window | Controls Help Window |
|:---:|:---:|
| ![Status Help](screenshots/bottom_status_help.png) | ![Controls Help](screenshots/bottom_controls_help.png) |

---

## Installing

You need a 3DS with custom firmware (e.g. Luma3DS) and FBI or another CIA installer.

1. Download `sm-3ds.cia` from the
   [Releases page](https://github.com/RUANRUI1995/sm-3ds/releases), or scan the
   QR code on that page with FBI ("Remote Install" -> "Scan QR Code").
   Releases marked **Beta** are test builds from a release branch.
2. Install the CIA with FBI.
3. Copy your ROM to the SD card, into this folder (create it if needed; the
   game also creates it on first start):

   ```
   sdmc:/3ds/Super Metroid 3DS/
   ```

   Any file name ending in `.smc` or `.sfc` works. Two ROMs are accepted, both
   identified by their headerless SHA-1 (a 512-byte copier header is stripped
   automatically):

   | ROM | Size | SHA-1 |
   |---|---|---|
   | Super Metroid (Japan, USA) | 3 MiB | `da957f0d63d14cb441d215462904c4fa8519c613` |

   PAL ROMs, other patches and translations are rejected, the aGuGu Chinese build among them
   (it is 4 MiB and hashes differently). The game shows an error screen with the expected
   hash if no valid ROM is found.
4. Start "Super Metroid 3DS Port" from the HOME menu. The sound needs your console's DSP firmware
   (`sdmc:/3ds/dspfirm.cdc`, the file other homebrew uses too). If it is missing or damaged the game
   says so and offers to extract it from the console itself (EXTRACT); without it the game runs, silent.
   It is Nintendo's, so it is never part of a download.

**Homebrew Launcher instead of a CIA:** every release also has `sm-3ds.3dsx`. Copy it to
`sdmc:/3ds/` (any name; a new download with the same name replaces the old one), put the ROM in the same folder as in step 3 and open it from the Homebrew
Launcher. Saves and settings are the same files as the CIA's. Its updater (OPTIONS -> UPDATES)
downloads the new `.3dsx` over the old one and starts it again (with Luma3DS; with another
launcher it quits to it and you open it again); it never installs anything as a title. A file
still named as the downloads up to v1.0.3 (`sm-3ds-v1.0.3.3dsx` and so on) becomes `sm-3ds.3dsx`
the first time v1.0.4 or later updates it.

Everything else the game writes lives in the same folder:

| Path | What |
|---|---|
| `saves/sm.srm` | in-game save files (the three save slots) |
| `saves/save0.sav` ... `saveN.sav` | save states (States tab), each with `.png` thumbnail and metadata |
| `config.ini` | options from the bottom screen (language included) |
| `retroachievements.ini` | RetroAchievements on/off, user name and login token |
| `lang/` | custom external language files (`.txt`) |
| `debug/` | logs, perf CSVs and dumps from the Debug tab |

---

## Controls

The port offers two control schemes selectable in **OPTIONS -> CONTROLS** (or by tapping the "?" button beside CONTROLS):

- **CLASSIC:** Maps 3DS buttons directly to original SNES buttons (D-pad/Circle Pad moves, B runs, A jumps, X fires, Select switches weapon, Y cancels weapon, R/L aim diagonally).
- **MODERN:** B runs (as in the original), L aims diagonally, R + X / Y / B fires missiles / super missiles / special weapons, Y rolls into morph ball. Every button can be remapped; on a New 3DS a weapon can go on ZL or ZR instead of R + a button.

**Skipping the intro:** while the intro plays, START opens a choice at the bottom of the screen: go to Ceres station (only the story is skipped) or straight to planet Zebes (Ceres, its tutorial, boss and escape are skipped too). B goes back to the intro.

**Charge beam pulls drops** (off by default; OPTIONS -> PLAY -> CHARGE PULLS DROPS): while the charge beam charges, the health and ammo enemies drop near Samus fly to her and are picked up.

**Auto bomb jump** (both schemes, on by default; OPTIONS -> PLAY -> AUTO BOMB JUMP): hold the bomb button in the morph ball and Samus climbs by herself, laying each bomb on the frame that keeps the infinite bomb jump going. Tapping the button lays bombs as always; letting go stops the climb. It does nothing in water or lava without the Gravity Suit, where bombs barely lift the ball.

**Auto run** (both schemes, off by default; OPTIONS -> PLAY -> AUTO RUN): Samus runs without the run button, but only after a moment of walking in one direction, so a short press is still a step. Holding the run button walks instead.

**Heavy physics** (off by default; OPTIONS -> PLAY -> HEAVY PHYSICS): Samus falls about twice as fast and jumps harder, closer to Zero Mission. The values are those of the optional Heavy Physics patch of [Super Metroid Redux](https://github.com/ShadowOne333/Super-Metroid-Redux); the automatic bomb jump keeps working with them.

The bottom screen is operated entirely by touch:
- **STATUS:** Tap weapons to equip them. **Hold down (0.5s)** on any item or beam to toggle it on/off without pausing. Tap reserve tanks to switch AUTO / MANUAL.
- **MAP:** Tap and drag to explore the map. Tap the zoom button to toggle 1X, 2X, and 3X zoom. Tap the item tracker button to view collected items by area.
- **STATES:** Tap `+ NEW` to save a state. Tap an existing state to open its detail window, load it, overwrite it, or assign a color tag.

---

## Languages

OPTIONS -> LANGUAGE switches the bottom screen and the game's message boxes (items, stations, save prompt) between:
- English
- Spanish (Español)
- Catalan (Català)
- French (Français)
- Portuguese (Português)
- Chinese (简体中文)
- Japanese (日本語)

Custom language files can also be added as UTF-8 text files on the SD card in `sdmc:/3ds/Super Metroid 3DS/lang/` without recompiling the game.

---

## RetroAchievements

The trophy tab connects directly to [RetroAchievements](https://retroachievements.org) (softcore mode). Tap **LOG IN** and enter your credentials using the 3DS software keyboard.
- Unlocks made while offline are automatically queued and synchronized once an internet connection is established.
- Unlock notifications can be displayed as popups on the top screen or over the bottom screen tab bar.

---

## Building

Needs devkitARM with libctru, citro2d/citro3d (the
[devkitPro](https://devkitpro.org/wiki/Getting_Started) `3ds-dev` group) and the
`3ds-curl 3ds-mbedtls 3ds-zlib` portlibs (`dkp-pacman -S 3ds-curl 3ds-mbedtls 3ds-zlib`; the
self-updater needs them), plus `cmake`, `git`, `curl` and Python 3. `makerom` and `bannertool` are committed
in `tools/bin/` (Linux x86-64); on Windows the build downloads a fixed `makerom.exe` once
(`tools/fetch-makerom.sh`: devkitPro's 0.19.0 drops the CIA version's minor number). No ROM is needed to build.

```sh
git clone https://github.com/tinaut1986/sm-3ds.git
cd sm-3ds
./build_3ds.sh          # interactive: build, optionally find the 3DS and send it
```

Or with make directly:

```sh
make -j FULL_NATIVE=1 cia                              # release CIA
make -j FULL_NATIVE=1 DEBUG_TOOLS=1 cia                # debug build with cheats/teleport
make -j FULL_NATIVE=1 3dsx                             # the Homebrew Launcher build
make -j FULL_NATIVE=1 ftp FTP_HOST=192.168.1.50        # build and upload via FTP
```

---

## Credits and License

- [snesrev](https://github.com/snesrev/sm): the C reimplementation of the game (`sm/`, MIT).
- [Charles Averill](https://github.com/CharlesAverill/sm-3ds): the initial 3DS port skeleton.
- [rcheevos](https://github.com/RetroAchievements/rcheevos): RetroAchievements library (MIT).
- [Super Metroid Redux](https://github.com/ShadowOne333/Super-Metroid-Redux) (ShadowOne333): the values of the HEAVY PHYSICS option, from its optional Heavy Physics patch.
- The 5x7 UI font, asset tooling, and UI framework come from the author's [Metroid: Zero Mission 3DS port](https://github.com/tinaut1986/mzm).

Super Metroid is © Nintendo; this project contains no copyrighted game data. Code is licensed under MIT (see `LICENSE`).
