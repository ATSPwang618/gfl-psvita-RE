# Third-party notices

The MIT license in [`LICENSE`](LICENSE) applies to this project's original
source code. It does not relicense third-party components, fonts, game data,
artwork, names, logos, or trademarks.

## nlohmann/json

`runtime/nlohmann/json.hpp` contains JSON for Modern C++ 3.11.3 by Niels
Lohmann and contributors. It is distributed under the MIT License; its
copyright and license notices are embedded in the header.

Source: <https://github.com/nlohmann/json>

## Noto Sans

`runtime/fonts/NotoSans-Regular.ttf` is distributed under the SIL Open Font
License 1.1. The license is included in `runtime/OFL.txt`.

Source: <https://github.com/notofonts/latin-greek-cyrillic>

## Noto Sans Simplified Chinese

`runtime/fonts/NotoSansHans-Regular.ttf` is Copyright 2014 Adobe Systems
Incorporated and is distributed under the Apache License 2.0. Its license
notice is embedded in the font; the complete license is included in
`runtime/APACHE-2.0.txt`.

## Girls' Frontline

Girls' Frontline names, logos, artwork, audio, story text, and other game
materials are property of their respective rights holders. They are not
covered by this project's MIT license. This is an unofficial fan project and
is not affiliated with or endorsed by MICA Team, Sunborn, or Darkwinter.

The extraction pipeline expects users to obtain story data themselves. The
`assets/` directory and VPKs with bundled story data are excluded from Git.
The standalone VPK under `realease/` contains the player, fonts, notices,
LiveArea artwork and UI assets, not the external story pack. The optional
startup media in `data/startup/` and screenshots remain subject to the
rights of their respective owners.

## Upstream and SDL

This fork retains the original [haskou/gfl-psvita](https://github.com/haskou/gfl-psvita)
MIT notice and incorporates upstream v0.12.0. BC-enabled builds use a modified
SDL 2.32.8 with the [Vita BC patch](runtime/patches/sdl-2.32.8-vita-bc.patch).
The distributed standalone VPK includes `licenses/SDL-LICENSE.txt`.
