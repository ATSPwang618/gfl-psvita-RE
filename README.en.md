# Girls’ Frontline Story Player · PS Vita

[简体中文](README.md) · **English** · [Video demo](https://www.bilibili.com/video/BV1myyTzhEHh) · [Technical guide](docs/guides/vita.en.md)

Read Girls’ Frontline stories offline on PS Vita. This unofficial refactor of [haskou/gfl-psvita](https://github.com/haskou/gfl-psvita) supports Chinese story packs, choices, autoplay, resume and favorites. **The VPK is a player, not the game client. It does not include story data.**

**[Download GirlsFrontline-v1.02.vpk](https://github.com/ATSPwang618/gfl-psvita-RE/releases/download/v1.02/GirlsFrontline-v1.02.vpk)** · [Release notes and checksum](https://github.com/ATSPwang618/gfl-psvita-RE/releases/tag/v1.02)

## First installation

1. Transfer the `.vpk` above to your PS Vita and install it with **VitaShell**.
2. Copy your own story pack to `ux0:data/GirlsFrontline/`. These four files must be directly inside that folder:

   ```text
   ux0:data/GirlsFrontline/
   ├── manifest.json
   ├── chapters.json
   ├── pack_index.json
   └── data.gfpak
   ```

3. Launch **少女前线故事版** from the home screen.

## Upgrade an existing installation

Already using the RE player (`GFLVN0002`) with data in `ux0:data/GirlsFrontline/`? **Install the new VPK over the old version. Do not uninstall it or recopy the story pack.**

1. Close the player and back up `progress.json` and `resume.json` if present.
2. Install the new VPK with VitaShell, confirm the replacement and launch the same bubble.

Using upstream `GFLVN0001` or a different data folder? Read the [migration notes](docs/guides/vita.en.md#1-installation-and-data-layout) first. [Pack creation, optional intro media and troubleshooting](docs/guides/vita.en.md)

## Versions and upstream

| Version | What it includes |
|---|---|
| **Current release v1.02 (01.02)** | Keeps the search-free lists, Chinese bubble title and external data directory. Reader settings use the same button glyphs as the menu, tappable volume segments, switches and live type preview. |
| [Upstream v0.12.0](https://github.com/haskou/gfl-psvita/tree/3d41d7027e52a0a63de2ae885bf9ddb2806df415) | Upstream incorporated earlier RE work. This fork then integrated its resume and favorites support, seven reader settings, skippable transitions, background and sprite prefetch, and frequency-based BC selection tool. |
| [Historical release v1.0 (01.00)](https://github.com/ATSPwang618/gfl-psvita-RE/releases/tag/v1.0) | Predates the new Continue, Favorites and Settings screens. For the features pictured here, use **01.02** at the top of this page. |

The pack determines the language. **Continue** restores one unfinished dialogue page or choice and its branch. Opening a story from its chapter starts it from the beginning. The first dialogue or choice in another story replaces the checkpoint. Finishing the bookmarked story clears it. Changing font size can repeat a few words. Music restarts and the backlog starts empty.

## Screenshots

![Main menu with Continue, Favorites, Settings and story categories](docs/screenshots/story-menu.jpg)

| Vita home bubble | LiveArea |
|---|---|
| ![Story player bubble](docs/screenshots/home-bubble.jpg) | ![LiveArea launch screen](docs/screenshots/livearea.jpg) |
| **Opening** | **Event selection** |
| ![Opening screen](docs/screenshots/opening.jpg) | ![Event list and poster](docs/screenshots/event-list.jpg) |
| **Reader settings** | **Story playback** |
| ![Reader settings and dialogue preview](docs/screenshots/reader-settings.jpg) | ![Dialogue, character art and Favorite control](docs/screenshots/dialogue.jpg) |

![Scrollable script view for the current scene](docs/screenshots/script.jpg)

## Controls

| Screen | PS Vita |
|---|---|
| Menu / lists | D-pad to navigate, Cross to confirm, Circle to return, Square to toggle read status where available |
| Story | Cross or tap to advance or skip a wait or transition. R toggles a favorite, Square opens history, Triangle toggles auto, Circle hides or restores the UI, START returns to the menu |
| Choices | D-pad to select, Cross to confirm, START to return to the menu |
| Settings | Up/down to select and left/right to adjust. Cross increases or toggles, Square resets settings, Circle saves and returns. Arrows, volume segments and switches are tappable |
| History / script | Tap the story toolbar to open the script. Scroll with the D-pad, close with Circle |
| OP | Tap the front screen or press Circle to skip the video. The static splash cannot be skipped |

Choose a 16–28 px dialogue size, slow/normal/fast/instant text, 1–10× autoplay and independent music and SFX levels. High contrast uses white on black. Reduced motion suppresses flashes, shakes and certain animations.

## Performance, diagnostics and development

- Compatible packs can use BC1/BC3 (DXT1/DXT5) textures with original-image fallback. On-demand pagination, buffered fonts, cached effects and branch-aware audio read-ahead reduce blocking work, but cold loads can still stall.
- Boot requests **444/222/222/111 MHz** for CPU/GPU/BUS/XBAR once. The VPK requests +109 MiB MAIN with a 320 MiB newlib heap, not additional CDRAM.
- With CatLog and VitaDeck configured, filter for `[GFLVN]` to troubleshoot loading. No log files are written on Vita. Include your version, chapter, actions and relevant logs when reporting issues.
- See the [technical guide](docs/guides/vita.en.md) for builds, imports, DXT, save behavior and validation limits. `runtime/` contains the player, `src/gflvn/` the Python parser, `tools/` the import/build tools and `tests/` regression tests.

Original code is [MIT licensed](LICENSE). Game assets, names and trademarks belong to their owners. See [third-party notices](THIRD_PARTY_NOTICES.md).
