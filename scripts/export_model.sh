#!/usr/bin/env bash
set -euo pipefail

MODEL_NAME=${1:-model-latest}
TARGET_DIR=${2:-exports}

mkdir -p "$TARGET_DIR"
cp -f "models/${MODEL_NAME}.tar.gz" "$TARGET_DIR/" 2>/dev/null || echo "Model not found; train first."
