# Windows spike (2026-12-16)
`MACHIN=... RAYLIB_WIN=... OPENSSL_WIN=... spike/windows/build.sh` -> build/win/{conn,overlay}.exe
Libraries used: raylib 5.0 win64 mingw-w64 release; msys2 ucrt64 openssl 4.1.1.

## Shown under Wine 6 (not on real Windows)
- conn.exe: connects to the realtime API, receives audio while sending 150 chunks. Only DLLs: system ones.
- overlay.exe: draws arrow and labels (Xvfb). Single file once libraylib.a is the only archive on the path.

## Not shown
Transparency, click-through, always-on-top, DPI scaling, the Arial font (absent in Wine, fell back to raylib's),
the Stop button, audio, screen capture.

## Gotchas
- Needs machin main with #846 and #848 (no workaround any more).
- raylib vs windows.h names clash: `-DNOGDI -DNOUSER`.
- `--static-link` is native-only; put only libraylib.a in the -L dir.
