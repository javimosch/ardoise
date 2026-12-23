#!/bin/sh
# Render the material library with machin-texgen (free, offline).
set -e
T=${TEXGEN_DIR:-$HOME/ai/machin-texgen}
out=$(cd "$(dirname "$0")/.." && pwd)/textures
tmp=$(mktemp -d); trap 'rm -rf "${tmp:?}"' EXIT
for p in brick:mossbrick roof:roof wood:herringbone stone:gravel grass:mossgrass; do
  (cd "$T" && TEXGEN_TELEMETRY=0 ./texgen render "materials/${p#*:}.mat" --out "$tmp/${p%:*}" --size 512 >/dev/null)
  cp "$tmp/${p%:*}/albedo.png" "$out/${p%:*}.png"
done
