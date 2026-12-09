#!/usr/bin/env bash
# ./sing.sh songs/test.json [child|female|male]  ->  out/test.wav
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
[ $# -ge 1 ] || { echo "usage: $0 <song.json> [child|female|male]" >&2; exit 1; }
mkdir -p "$here/out"
"$here/chimera-vocal-synth/target/release/chimera" render notes "$1" "$here/out/$(basename "$1" .json)" "${2:-child}"
