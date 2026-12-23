#!/bin/sh
# Spike build of the connection and overlay for Windows x86-64.
# Needs zig, a machin with javimosch/machin#846 and #848, RAYLIB_WIN (raylib mingw release dir)
# and OPENSSL_WIN (msys2 ucrt64 openssl dir with include/ and lib/).
set -e
cd "$(dirname "$0")/../.."
M=${MACHIN:-machin}
mkdir -p build/win/lib
# only the static archive, or the linker picks raylib.dll
cp "$RAYLIB_WIN/lib/libraylib.a" build/win/lib/
"$M" encode spike/windows/conn.src > build/win/conn.mfl
MACHIN_WIN_OPENSSL="$OPENSSL_WIN" "$M" build build/win/conn.mfl --target windows -o build/win/conn.exe
# the overlay is the Linux source with Windows libraries and a Windows font
sed -e 's/link "raylib" link "GL".*$/link "raylib" link "opengl32" link "gdi32" link "winmm"/' \
    -e 's#/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf#C:/Windows/Fonts/arialbd.ttf#' src/overlay.src > build/win/overlay.src
"$M" encode src/state.src build/win/overlay.src spike/windows/overlay_main.src > build/win/overlay.mfl
"$M" build build/win/overlay.mfl --target windows -o build/win/overlay.exe \
    --cflags "-I$RAYLIB_WIN/include -DNOGDI -DNOUSER" --ldflags "-L$PWD/build/win/lib"
ls -l build/win/*.exe
