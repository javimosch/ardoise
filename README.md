<p align="center"><img src="docs/icon.svg" width="112" alt="ardoise"></p>

# ardoise

A voice teacher that looks at your focused window and points at things on it with arrows and labels, over your desktop. It can also draw 2D shapes and simple 3D models. A Linux spike, written in [machin](https://github.com/javimosch/machin). Site: https://javimosch.github.io/ardoise/

## Run
    ./build.sh            # needs machin v0.153.0 or later
    ./install-shortcut.sh # desktop icon "Ardoise"
    build/ardoise start   # build/ardoise guide for all commands

Needs: X11 with a compositor, PulseAudio, `OPENROUTER_API_KEY` in the environment (or in `~/.config/ardoise/env` for the desktop shortcut), `node` and `cell` (3D), a raylib 5.0 static release in `vendor/`, and `forma-3d@0.4.5` in `vendor/forma/package`.
The OpenRouter key needs enough remaining budget for a realtime session.

Env: `ARDOISE_LANG` (default English), `ARDOISE_SCRIPT_MODEL` (default claude-haiku-5.5; claude-sonnet-5.5 draws better and costs about 20x more).

## Your screen
`look` and `point_at` send a picture of the **focused window only** to `ARDOISE_VISION_MODEL` (default google/gemini-3.8-flash) through OpenRouter, when the teacher calls them. The change watcher compares 48x27 thumbnails locally and sends no image.

## How it works
- `serve`: OpenRouter realtime session (default `google/gemini-3.8-live`); tools `draw`, `show_3d`, `clear_board`.
- `overlay`: transparent click-through raylib window reading `$XDG_RUNTIME_DIR/ardoise/*.json` (else `~/.cache/ardoise`).
- `pill`: the Stop call button.
- 3D: a text model (`ARDOISE_SCRIPT_MODEL`) writes a forma script, run jailed with `cell` (no network, one writable folder).

Textures: `tools/textures.sh` renders them with [machin-texgen](https://github.com/javimosch/machin-texgen); `tools/texture.py` applies them by material name and bakes the shading.

A vision model (`ARDOISE_CRITIC_MODEL`) then looks at a diavolo shot and may correct the script.

Library: forma scripts in `ARDOISE_EXAMPLES` (off by default) are shown as is on an exact name match; on a partial match they are sent to the script model as examples.

forma is GPL-3.0-or-later: run only, never committed or shipped.

## Not done
Screen size is fixed at 1920x1080. No automated tests. No echo cancellation: use a headset.

## License
MIT, see [LICENSE](LICENSE). forma (GPL-3.0-or-later) is not part of this repo.
