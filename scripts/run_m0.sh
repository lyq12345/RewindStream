#!/usr/bin/env bash
set -euo pipefail

project_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$project_dir"

python -m rewindstream simulate --config configs/m0.yaml --policy live_only
python -m rewindstream simulate --config configs/m0.yaml --policy rewind_threshold
