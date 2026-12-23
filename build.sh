#!/bin/sh
# Needs machin v0.153.0 or later (wss send while receiving).
set -e
cd "$(dirname "$0")"
M=${MACHIN:-machin}
R=$PWD/vendor/raylib-5.0_linux_amd64
mkdir -p build
"$M" encode src/*.src > build/ardoise.mfl
"$M" build build/ardoise.mfl -o build/ardoise --cflags "-I$R/include" --ldflags "-L$R/lib -L$PWD/vendor" --static-link raylib
