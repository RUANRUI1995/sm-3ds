# Project notes for Claude

Native Nintendo 3DS port of **Super Metroid**, with stereoscopic 3D as the end
goal. The owner already shipped the same kind of port for Metroid: Zero Mission
(`../mzm`), and that port is the reference for everything here.

**Start every session by reading [`docs/PLAN.md`](docs/PLAN.md).** It holds the
phase roadmap, the task specs with acceptance criteria, and the decisions log.
The next session starts from that file, not from chat history.

Each fact lives in one place; keep that place current in the same change that alters it:

| What changed | Update |
|---|---|
| A task finished | tick it in PLAN; anything non-obvious goes to the decisions log |
| A task added, changed, split or dropped | its spec in PLAN (IDs are never reused or renumbered); a dropped one stays, struck through, with the reason in the decisions log |
| Priorities (the owner reorders, or a task becomes blocked) | the **Priority** line in PLAN's Status, and why in the decisions log |
| A branch opened, handed to the owner for testing, confirmed or merged | the branch table in PLAN's Status |
| A bug found or fixed | its GitHub issue (what, which commit, what to check); never a copy in PLAN |
| A tool, option, file format or workflow added or changed | its doc (`docs/debug-tools.md`, `tools/*/README.md`, this file's Build section) |
| A player-facing English string added or changed | its line in every `romfs/lang/*.txt` and `docs/lang-template.txt` (`docs/translations.md`, "For the code") |

PLAN's Status section holds only what no other place records: open branches, what
waits for the owner's check, and the priority order. Do not grow it into a summary of
issues or specs.

## Language

- Chat with the owner in **Spanish (castellano)**.
- All code, comments, identifiers, commit messages and docs: **English**.
- Exception: the game code inherited from snesrev (`sm/src/`) keeps its own style.
  Do not churn it.

## Where things come from

| Path | Origin | Notes |
|---|---|---|
| `source/` | CharlesAverill/sm-3ds, now mostly ours | 3DS frontend: `main.c` (libctru `hid` for input, NDSP for audio), ROM loader, bottom UI (`bottom_ui.c`, `ui_draw.c`, `ui_font.c`), cheats, map and teleport (`sm_map.c`, `sm_warp.c`), debug tools. |
| `sm/` (vendored, plain directory) | CharlesAverill/sm-3ds-lib @ `d4e4f42` = snesrev/sm `main` + 4 commits | The game: C reimplementation of the whole ROM plus an SNES emulator (`sm/src/snes/`) used as reference/fallback. Edited in place, committed in this repo. MIT (snesrev, elzo_d) + Opus BSD: keep `sm/LICENSE.txt`. It still builds as the original PC version on Linux (`make -C sm`, needs `libsdl2-dev`), including the native-vs-ROM frame comparison. |
| `third_party/rcheevos/` (vendored) | RetroAchievements/rcheevos, mzm's copy (`VERSION.txt`) | RetroAchievements library, MIT. No local changes: updates are a straight re-copy. |
| `third_party/sdl_keys/` (vendored) | SDL 2.32 `SDL_keycode.h` / `SDL_scancode.h` (zlib) | The only trace of SDL in the 3DS build: `sm/src/config.c` names keys the SDL way. The `SDL/` submodule is gone. |
| `romfs/` | | The port's language files (`lang/*.txt`, `docs/translations.md`) and a `blank` placeholder. Never put a ROM here: the ROM is read from `sdmc:/3ds/Super Metroid 3DS/` at runtime (PLAN P1.1). |

Other local checkouts:

- `../mzm`: the Zero Mission 3DS port (`tinaut1986/mzm`). Reference code, see
  the reuse map in PLAN.

## Keeping the fork small

The fork exists for the Chinese build; everything else stays upstream's. Every line of ours
is a line to re-merge by hand the next time upstream moves, and a conflict resolved the wrong
way reads like an upstream bug.

- **Change a value before adding a function**: a path, a table row, a flag, a hash. Most of
  the Chinese work is exactly that, and a changed value merges as a one-line conflict.
- **Delete rather than keep behind a flag.** A feature that is off occupies the same lines in
  the same files as one that is on; a feature that is gone conflicts with nothing. This is why
  sm-3ds has no top-screen translation module left to maintain.
- **Keep port-only code in files upstream does not have**, and keep edits inside upstream files
  to the smallest hunk: one hook call, one branch, not a rewritten function.
- **When an upstream file must change, put the whole addition in one place** -- a block with a
  comment naming the fork -- so the next merge is one decision, not five scattered ones.
- Chinese text and fonts belong to the port's own layer (`source/` and `romfs/`). What goes into upstream's
  game code is the minimum that layer cannot do itself.

## What `snesrev/sm` is (and is not)

It is **not** a matching decompilation like mzm. It is a hand-written C
reimplementation, one `sm_XX.c` file per ROM bank (~85k lines), validated by
running the real ROM on the bundled CPU emulator in lockstep and comparing RAM
frame by frame. Consequences:

- The ROM is still required at runtime (graphics, levels, music data).
- It is **not the original code**: anything that expects the original's internals (direct-page scratch, the stack, exact timing) is
  not there. The game's variables are at the original's WRAM addresses, so RetroAchievements and original `.srm` saves work, but
  the RA set needs a table for what it reads outside them (`kDpTags` in `source/retro_ach.c`, PLAN P4.4): adapted to the set as
  it is, to be redone if the set changes (`tools/ra-tags/dp_tags.py`).
- Gaps or bugs in the C can be found by running both side by side and comparing
  snapshots (`sm/src/sm_cpu_infra.c`). This is the main debugging tool for game
  logic problems.
- Video (`sm/src/snes/ppu.c`) and audio (`sm/src/spc_player.c`, `dsp.c`) are
  emulated hardware, rendered on the CPU. That, not the game logic, is the
  performance problem on 3DS.

## Git and GitHub

- **Every push, PR, issue and release goes to `tinaut1986/sm-3ds`.** Never to
  CharlesAverill or snesrev.
  - `origin` = `tinaut1986/sm-3ds`, `upstream` = `CharlesAverill/sm-3ds`.
  - The push URL of `upstream` is set to `DISABLED` as a safety net (local
    config; redo it in a fresh clone with
    `git remote set-url --push upstream DISABLED`).
- `gh repo set-default tinaut1986/sm-3ds` has been run (`remote.origin.gh-resolved=base`).
  Re-run it in a fresh clone, otherwise `gh` targets the fork parent.
- Issues are enabled on `tinaut1986/sm-3ds` and used for playtest bugs.

### Branches

- `main` = stable. Only receives `--no-ff` merges of a finished release branch.
- `release/vX.Y.Z` = the current release line; work accumulates here, and being
  on it means "not stable yet". Active line: see PLAN.md header.
- Topic branches (`feat/...`, `fix/...`, `perf/...`, `chore/...`) are cut from
  the active release branch and merged back into it with `--no-ff`.
- Never commit directly on `main` or `release/*`. Commit only when the owner asks.
- Version numbers: minor = milestone, patch = fix round. Ask before a minor
  bump; never infer one. The version is derived from git (tag, or the
  `release/*` branch name plus counts, see `make print-version`); nothing to
  bump by hand.

### Releases (installer on GitHub)

`.github/workflows/build-release.yml` builds the CIA and the `.3dsx` on any `v*` tag push (and
on manual dispatch) and publishes a GitHub Release with both and a QR code (PLAN P4.20: the 3dsx updates
itself from the release's `.3dsx`, `source/hb_install.c`).
The channel depends on whether `main` can reach the tagged commit:

| Built from | Channel |
|---|---|
| Tag on an unmerged `release/*` branch | `Beta` (pre-release) |
| Tag on `main`, or on a commit merged into `main` | `Release` |
| Manual dispatch on any branch | `Beta` |

**First, for either path:** write `docs/release-notes/<tag>.md` on a topic branch, show it
to the owner and merge it into the release branch **before** the tag exists. Do it unprompted
whenever a tag is about to be made (next section).

**Beta**: tag the release branch, push branch then tag.

```sh
git tag -a v0.1.0 -m "v0.1.0"
git push origin release/v0.1.0
git push origin v0.1.0
```

**Stable**: merge into `main`, tag the merge, push **main before the tag**
(the tag build checks reachability from `origin/main`).

```sh
git checkout main
git merge --no-ff release/v0.1.0
git tag -a v0.1.0 -m "v0.1.0"
git push origin main
git push origin v0.1.0
```

A tag already shipped as a beta is promoted by re-running the workflow from the
Actions tab **on the tag itself** (not on `main`, which would describe as
`vX.Y.Z-1-g<hash>` and create a second page). That is only valid if **nothing was
committed after the beta's tag**: the CI rebuilds the tag's commit, so later commits would
be on `main` but missing from the "stable" build. If there are any, tag the next version.
Old beta pages stay on GitHub as history; do not delete them.

### This fork's Chinese tags (`vX.Y.Zc`)

This fork publishes the Chinese build under the upstream release it derives from plus a
`c`: `v1.0.10c` is upstream v1.0.10 with the Chinese work on top. The three numbers still
order the build (`source/updater_parse.c` reads `1.0.10c` as 1.0.10), so the tag sorts on
its upstream release and below the next one.

- The branch flow above is upstream's; this fork commits on `main` and tags there.
- A fix to an already published version **re-cuts the same tag** (`git tag -d`, `git tag
  -a`, `git push --force origin vX.Y.Zc`) instead of minting a new number. The workflow
  drops that tag's page before publishing (action-gh-release replaces the assets of an
  existing page but keeps its old title and body); the tag itself stays.
- A console already running this build is not offered a re-cut of the same number
  (`Updater_IsNewer` compares the numbers): it has to be installed once by hand.
- The changelog starts at the upstream tag, so the fork carries it too (`v1.0.10`). A
  fork's clone has no upstream tags otherwise, and `git describe` would list the whole
  history.
- The updater asks `RUANRUI1995/sm-3ds` (`source/updater.c`), never the parent repository:
  the parent's builds are English and score the same or higher, so it would offer to
  replace this one with them.

### What is Chinese, and what is not

- **The bottom screen** (map, status and equipment, save states, controls, options, debug):
  translated by the port itself (`bottom_ui.c`, `ui_draw.c`, `romfs/lang/*.txt`) with a 12 px
  font of its own. This is where the Chinese work lives.
- **The top screen and the game's own texts**: **the ROM's own, and nothing of the port's.**
  The module that rewrote the top screen in place (`game_text_screens.c`) is gone, not
  switched off: it needed a VRAM word that nothing on screen was using for every glyph, the
  SNES has 64 KiB and the game fills them, so a screen with a picture on it either ran out of
  room or had Chinese drawn over the picture (the pause screen's Samus). Four rounds of fixes
  only moved the failure between screens.
- **The ROM accepted is the retail one only** (`rom_loader.c`, `kRomVariants`). The aGuGu
  Chinese build was accepted until v1.0.10c's last cut and is not any more: it is the retail
  ROM with text and graphics replaced in place plus 1 MiB of CJK font, and the menus it
  assembles with its own code -- item names, the intro's pages -- are indexed here against a
  font area the patch repurposed, so they arrive as noise. Its pictures came through, which is
  why it looked half translated rather than broken. Making it read like the patch does would
  mean reimplementing that patch's decoder and font loading in the port: a porting job, not a
  repair, and the bottom screen already carries the Chinese.
  `romfs/lang/zh.txt` has no `[message boxes]` section, so on the retail ROM the in-game
  message boxes read English, as the game has them.

### Release notes (shown in the updater)

One file per tag, `docs/release-notes/vX.Y.Z.md` (example in its README): 3 to 6 short
lines, each starting with `- `, plain text for the player, in English, under ~2.5 KB (the
console's font is 5x7: no tables, links or images). The CI copies it into the release body
between `<!-- sm-notes -->` markers (and warns if it is missing); the console reads it from
the releases list it already downloads and shows it **before** the player installs (OPTIONS ->
WHAT'S NEW, and a button on the "new version" prompt). The marker must stay identical in the
workflow and in `source/updater_parse.c`.

What to list: only what is new since the previous tag, beta or stable (the owner's rule,
2026-11-16: the updater already shows the notes of the betas in between). Write it when the tag is made, as one summary of the range
(`git log <prev>..HEAD`), not one line per commit.

### The channel is baked into the binary

The workflow decides Beta or Release (above) before building and passes `CHANNEL=beta` or
`CHANNEL=release` to make. `build/version.h` then carries `APP_IS_BETA` and
`APP_VERSION_LABEL` ("vX.Y.Z BETA"); the label is what the UI and logs show, `APP_VERSION`
stays the plain number (user-agent, file names, comparisons). Local and dev builds leave
`CHANNEL` empty. `Updater_IsNewerBuild` lets a beta build see the stable release of its own
version as newer (never its own pre-release page, or it would offer to install itself forever).
Builds from before this change carry no marker.

### After tagging

After **every** tag, beta or stable, rename the release branch to the next patch at once
(before more work or any build) and delete the old remote branch. The build version comes
from the branch name; otherwise dev builds call themselves `vX.Y.Z-dev.N` and the console
offers the already published `vX.Y.Z` as an update. Do the steps one at a time (or with
`set -e`) and check with `git ls-remote`: a `;`-separated script keeps running after a failed
`&&` and once deleted a remote branch before the new one was pushed.

```sh
git branch -m release/v0.1.0 release/v0.1.1
git branch --unset-upstream
git push -u origin release/v0.1.1
git push origin --delete release/v0.1.0
```

The workflow uses the workflow file **at the tagged commit**, and it refuses to
build if a `.smc`/`.sfc` is present in `romfs/`.

**Discord**: every run of `.github/workflows/build-release.yml` announces the version on the Discord server (Tinaut's 3DS Ports): a stable in #announcements, pinging the project's role, a beta in #beta-testing, with `docs/release-notes/<tag>.md` as the text (one more reason to write it before the tag). Don't post it by hand. It needs the repo secrets `DISCORD_WEBHOOK_RELEASE` and `DISCORD_WEBHOOK_BETA` (without them the step is skipped); a re-run of the workflow posts again.

## ROM and legal

- Never commit, package or upload a ROM, nor any build that contains one.
- Never ship the DSP firmware (`sdmc:/3ds/dspfirm.cdc`) either: the game checks it at start and
  extracts it from the console's own Home Menu on request (`source/dsp_firm.c`, PLAN P4.24).
- Supported ROM: Super Metroid (Japan, USA), headerless, sha1
  `da957f0d63d14cb441d215462904c4fa8519c613`.
- Code license: MIT (sm-3ds), plus snesrev's own license for `sm/`. Keep both.

## Build

Toolchain lives in `/opt/devkitpro` (devkitARM, libctru, citro2d/3d, and the portlibs
`3ds-curl 3ds-mbedtls 3ds-zlib` for the self-updater; CI uses
the `devkitpro/devkitarm:20260610` image, same as mzm, and installs those with `dkp-pacman`). `bannertool` and
`makerom` are committed in `tools/bin/` (copied from mzm). On Windows the Makefile uses devkitPro's
`bannertool.exe` but not its `makerom.exe` (0.19.0 drops the title version's minor number,
3DSGuy/Project_CTR#169): `tools/fetch-makerom.sh` downloads the owner's fixed build once into `AppData\Local\3ds-tools`.
On Windows run plain `make` from devkitPro's MSYS2 shell; `./build_3ds.sh` also works from Git Bash (it runs make
through devkitPro's bash: make started from Git Bash loses its exported variables in the sub-make).

```sh
export DEVKITPRO=/opt/devkitpro DEVKITARM=/opt/devkitpro/devkitARM
export PATH=$PWD/tools/bin:/opt/devkitpro/tools/bin:$PATH
make -j FULL_NATIVE=1 cia       # -> output/SuperMetroid3DSPort.cia
make -j FULL_NATIVE=1 ftp FTP_HOST=<3ds ip>   # build + upload to /cias/
```

`DEBUG_TOOLS=1` adds the Debug tab, the teleport and the Status-tab cheats (a
plain `make` leaves them out; CI passes 1 for Beta builds and 0 for Release ones,
by the same "reachable from main" rule as the channel). It goes
through `build/build_config.h`, so switching it needs no clean. See
`docs/debug-tools.md`.

`./build_3ds.sh` (`tools/build_3ds.py`, from mzm) wraps the same steps: it
can scan the LAN for the console's FTP server (port
5000) and upload the CIA as `cias/sm-3ds-<version>.cia`. `--mode debug|prod`
(debug by default), `--ftp [IP]`, `--no-ftp`, `--clean`, `--dry-run`, `--3dsx` (the Homebrew Launcher build;
with `--install`, for a game opened as a 3dsx); no flags =
interactive menu. The last IP
is kept in `.3ds_ftp_ip` (gitignored).

`FULL_NATIVE`: run only the C game code, never the ROM on the emulated CPU.
The CIA never contains the ROM. At runtime it reads any `.smc`/`.sfc` in
`sdmc:/3ds/Super Metroid 3DS/` whose headerless sha1 matches the JU ROM, and shows
an error screen otherwise. Saves, `config.ini`, `debug/` and the RetroAchievements badge cache
(`badges/`) live in that folder too.

Host-side tools (no console needed; the ones that run the game need a local ROM,
never committed): `tools/ui-preview/build.sh` renders the bottom-screen tabs to PNG,
`tools/warp-test/run.sh` boots the game headless and checks the teleport into every
room, `tools/stereo-test/run.sh` checks the stereo depth mapping (no ROM), `./run_workbench.sh` (`tools/layer-workbench/`, README) looks at every room layer by layer and saves which blocks or layers go to another 3D plane in `source/sm_plane_fixes.inc`,
`tools/ra-tags/dp_tags.py` (docstring) checks the RetroAchievements table against the set the console saved,
`tools/game-text/` (README) finds a screen's text for the game's translation, `tools/scene-rec/decode.py` turns a scene recording from the console into PNGs/mp4,
`tools/auto-bomb-test/run.sh` checks the automatic bomb jump climbs three shafts, `tools/perf-csv/analyze.py FILE.csv` summarises a PERF RECORDER recording (fps, a steady frame, tile events, what the frames over budget were doing),
`tools/sm-link/` drives a running debug build from the PC over its FTP server (below, "The console in the loop"),
`tools/update-mock-server.py` serves a fake releases list (with notes) so the updater can be tried without publishing: put its URL in `update_url.txt` in the data folder, and do not accept the install of a CIA (`--3dsx` serves the Homebrew Launcher build, whose install only replaces its own file)
(see `docs/debug-tools.md`). Installing on the owner's console: FBI's FTP server, `curl -T
output/SuperMetroid3DSPort.cia ftp://<3ds-ip>:5000/cias/sm-3ds-dev.cia`; files from the
console come back the same way (`/3ds/Super Metroid 3DS/debug/`, Luma dumps in
`/luma/dumps/arm11/`).

Test on hardware whenever performance is involved; Azahar is fine for logic
but its timings say nothing about Old 3DS.

Host regression tests: `make test SM_ROM=/path/rom.sfc` (~90 s, `TEST_ARGS=--full`
adds the teleport test), see `tools/test/README.md`. Run them before merging anything
that touches the game, the renderer or the audio.

### The console in the loop (for Claude)

A debug build running on the owner's console can be reached from this machine (same LAN, the
IP in `.3ds_ftp_ip`) once **DEBUG TOOLS -> FTP SERVER** is on; it comes back by itself after a
relaunch. Nothing needs FBI or closing the game:

```sh
IP=$(cat .3ds_ftp_ip)
./build_3ds.sh --install "$IP"                      # build, upload, install over the running game, relaunch
curl -u sm3ds:5ZSf8NWHthXUuUJx "ftp://$IP:5000/3ds/Super%20Metroid%203DS/debug/"   # list / fetch the debug files
tools/sm-link/sm-link.py wait && tools/sm-link/sm-link.py run SCRIPT   # drive the game
```

**The FTP login** (debug builds and the install-only server below): user `sm3ds`, password
`5ZSf8NWHthXUuUJx`, defined in `source/ftp_credentials.h` (the tools read it from there; keep both in
step). Plain `curl` needs `-u sm3ds:5ZSf8NWHthXUuUJx`. The password is in the repository and the
binary: it keeps an accidental client out, it is not a secret.

**Production builds** have no FTP unless `dev-ftp.txt` exists in `/3ds/Super Metroid 3DS/` (the
owner creates it once, over FTP, while a debug build is installed): then they start an
install-only server (only `/3ds/Super Metroid 3DS/update/`, no remote control, the address and a
CANCEL button on the bottom screen), enough for `./build_3ds.sh --install`. See `docs/debug-tools.md`.
Players never see it; do not put it in the release notes.

`tools/sm-link/sm-link.py` presses buttons, taps, saves and loads states, takes screenshots and
reads state and memory (`docs/debug-tools.md`, "FTP SERVER and remote control"). Say before
driving the game or installing while the owner is playing: an install loses unsaved progress.
If the connection is refused, ask for the address the FTP SERVER cell shows; do not scan the
network without need. The first build with the server arrives the old way (FBI / ftpd `cias/`).
