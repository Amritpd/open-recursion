#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
p=calibration/hermes_desk/p049b
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cat "$p/../p048/Recognition.lean" "$p/Elicit.lean" > "$tmp/Replay.lean"
lean -j1 -DwarningAsError=true "$tmp/Replay.lean"
