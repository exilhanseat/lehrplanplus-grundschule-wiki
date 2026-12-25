#!/bin/bash
# Packs lehrplan-wiki/ into output/lehrplan-wiki.zip, the file teachers upload.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p output && rm -f output/lehrplan-wiki.zip
zip -qrX output/lehrplan-wiki.zip lehrplan-wiki -x '*.DS_Store'
ls -lh output/lehrplan-wiki.zip
