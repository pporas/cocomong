#!/usr/bin/env bash
# Fetches and builds the CHIMERA voice synthesizer. Needs git, a C compiler and Rust (https://rustup.rs).
set -euo pipefail
cd "$(dirname "$0")"
rev=30f0e9377bfe58ef5c90a3efe5e08bbfd3eb04ef
[ -d chimera-vocal-synth ] || git clone https://github.com/jamesondh/chimera-vocal-synth
git -C chimera-vocal-synth checkout -q --detach "$rev"
cd chimera-vocal-synth && cargo build --release -p chimera-cli
