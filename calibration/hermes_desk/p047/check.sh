#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
p=calibration/hermes_desk/p047
lean -j1 -DwarningAsError=true "$p/Memory.lean"
