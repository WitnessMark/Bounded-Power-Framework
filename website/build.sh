#!/bin/sh
# Rebuild the website in docs/ and test it. Usage: website/build.sh
# Reads the framework from this repository as it is now.
set -e
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 build_data.py .. "$work/data.js"
python3 build_reading.py .. "$work"
python3 build_maps.py .. "$work"
python3 build_assets.py "$work" ../docs
node test_startup.cjs
