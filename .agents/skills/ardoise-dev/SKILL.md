---
name: ardoise-dev
description: Build, run, test and debug ardoise (voice tutor that draws on the screen, in MFL). Use before changing voice, overlay, screen reading, pointing or the landing page.
---
# ardoise-dev

## Build and test
- `./build.sh` needs machin main with javimosch/machin#846 (concurrent wss send/recv) and, for Windows, #848.
- No microphone needed: `ardoise draw`, `ardoise point A,B`, `ardoise serve --no-mic` + text written to `$ARDOISE_DIR/say.txt`.
- Commands that call OpenRouter need `OPENROUTER_API_KEY` in the environment.
- `ARDOISE_DIR` isolates a test run; `ARDOISE_WINDOW=<xid>` pins the window `look`/`point` read, so tests never capture private windows.
- Verify visually: `ardoise overlay` for a few seconds, then `import -window root`.

## Voice (OpenRouter realtime, Gemini Live)
- The session reserves budget: a key limit of $1 gives 403 "budget insufficient"; $2 works.
- Measured voice cost about $0.025 per minute.
- Gemini continues by itself after a function_call_output; do not send response.create.

## Seeing and pointing
- Vision model matters. On a motherboard photo: gemini-3.8-flash put all labels right (~$0.002, ~4 s); claude-haiku-5.5 and qwen3.8-omni-flash were cheaper and mostly wrong. Re-benchmark before switching.
- Only the focused window is captured. The change watcher compares 48x27 thumbnails locally.
- Points are [y,x] on a 0..1000 scale. Board units = screen px / 1.2, board starts at y=27.
- Arrows go stale on scroll or window change; they are cleared, not tracked.

## Overlay and desktop
- Transparent raylib window: no MSAA flag (it yields an opaque depth-24 visual).
- A desktop launcher gets no shell setup: XDG_RUNTIME_DIR may be unset and `node` may be v8. Pick the newest ~/.nvm node.

## Still open
Live Stop-button click never tested; no echo cancellation; Linux X11 only.
