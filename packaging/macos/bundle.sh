#!/bin/sh
# Builds target/release/Echoflow.app, Echoflow-macOS.dmg (install) and
# Echoflow-macOS.zip (auto-update payload).
# --universal: build arm64 + x86_64 and lipo them (release builds).
set -eu
cd "$(dirname "$0")/../.."
APP=target/release/Echoflow.app
VERSION=$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -1)
rm -rf "$APP"
mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources"
if [ "${1:-}" = "--universal" ]; then
  rustup target add aarch64-apple-darwin x86_64-apple-darwin
  cargo build --release --target aarch64-apple-darwin
  cargo build --release --target x86_64-apple-darwin
  lipo -create -output "$APP/Contents/MacOS/echoflow" \
    target/aarch64-apple-darwin/release/echoflow \
    target/x86_64-apple-darwin/release/echoflow
else
  cargo build --release
  cp target/release/echoflow "$APP/Contents/MacOS/echoflow"
fi
cp assets/icons/icon.icns "$APP/Contents/Resources/Echoflow.icns"
sed "s/@VERSION@/$VERSION/g" packaging/macos/Info.plist > "$APP/Contents/Info.plist"
# Ad-hoc signature: macOS only grants Bluetooth access to a signed bundle.
codesign --force --deep --sign - "$APP"
rm -f target/release/Echoflow-macOS.zip
ditto -c -k --keepParent "$APP" target/release/Echoflow-macOS.zip
# DMG holds the app plus an Applications link for drag-to-install.
DMG_DIR=target/release/dmg
rm -rf "$DMG_DIR"
mkdir -p "$DMG_DIR"
cp -R "$APP" "$DMG_DIR/"
ln -s /Applications "$DMG_DIR/Applications"
hdiutil create -volname Echoflow -srcfolder "$DMG_DIR" -ov -format UDZO target/release/Echoflow-macOS.dmg
rm -rf "$DMG_DIR"
echo "Built $APP, Echoflow-macOS.dmg and Echoflow-macOS.zip"
