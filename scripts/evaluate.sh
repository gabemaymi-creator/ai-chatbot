#!/usr/bin/env bash
set -euo pipefail

mkdir -p reports

# NLU evaluation
rasa test nlu --nlu data/nlu.yml --config config.yml --out reports "$@"

# Story evaluation
rasa test --stories data/stories.yml --out reports "$@"
