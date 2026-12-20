#!/usr/bin/env bash
# Usage: build_deb.sh <bundle-dir> <version> <out-dir>
set -euo pipefail
BUNDLE="$1"; VERSION="$2"; OUT="$3"
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(mktemp -d)"
ARCH="$(dpkg --print-architecture)"

mkdir -p "$ROOT/opt" "$ROOT/DEBIAN" "$ROOT/usr/share/applications" \
         "$ROOT/usr/share/icons/hicolor/512x512/apps" "$ROOT/usr/bin"
cp -r "$BUNDLE" "$ROOT/opt/fluteorg"
cp "$HERE/fluteorg.desktop" "$ROOT/usr/share/applications/fluteorg.desktop"
cp "$HERE/../icons/fluteorg.png" "$ROOT/usr/share/icons/hicolor/512x512/apps/fluteorg.png"
ln -s /opt/fluteorg/fluteorg "$ROOT/usr/bin/fluteorg"

cat > "$ROOT/DEBIAN/control" <<CTRL
Package: fluteorg
Version: $VERSION
Section: education
Priority: optional
Architecture: $ARCH
Maintainer: fluteorg
Depends: libgtk-3-0, gir1.2-webkit2-4.1 | gir1.2-webkit2-4.0
Description: Learn languages by reading
 fluteorg is a desktop app for learning languages by reading text.
 It is based on Lute v3 (MIT).
CTRL

mkdir -p "$OUT"
dpkg-deb --build --root-owner-group "$ROOT" "$OUT/fluteorg_${VERSION}_${ARCH}.deb"
rm -rf "$ROOT"
