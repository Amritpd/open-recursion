#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
lean -DwarningAsError=true calibration/hermes_desk/p041/Sovereign.lean
