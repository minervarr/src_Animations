#!/usr/bin/env bash
# Usage: ./render.sh [l|m|h|k] scene_file SceneA [SceneB ...]   (renders scenes in parallel)
set -euo pipefail
q="${1:?quality l|m|h|k}"; file="${2:?scene file}"; shift 2
printf '%s\n' "$@" | xargs -P "$(nproc)" -I{} uv run manim -q"$q" "$file" {}
