#!/usr/bin/env bash
set -euo pipefail

# Train model with current data; model stored in models/
rasa train --fixed-model-name model-latest "$@"
