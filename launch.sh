#!/bin/sh
# Desktop shortcut entry point. Put OPENROUTER_API_KEY=... in ~/.config/ardoise/env (chmod 600).
export PATH="$HOME/.local/bin:$PATH"
cd "$(dirname "$0")"
[ -f "$HOME/.config/ardoise/env" ] && . "$HOME/.config/ardoise/env" && export OPENROUTER_API_KEY
ARDOISE_HOME=$PWD exec build/ardoise start
