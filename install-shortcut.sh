#!/bin/sh
set -e
here=$(cd "$(dirname "$0")" && pwd)
for d in "$HOME/.local/share/applications" "$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")"; do
  mkdir -p "$d"
  cat > "$d/ardoise.desktop" <<EOT
[Desktop Entry]
Type=Application
Name=Ardoise
Comment=A voice teacher that draws on your screen
Exec=$here/launch.sh
Icon=applications-education
Terminal=false
Categories=Education;
EOT
  chmod +x "$d/ardoise.desktop"
  gio set "$d/ardoise.desktop" metadata::trusted true 2>/dev/null || true
done
