#!/usr/bin/env bash

set -e

cd "$(dirname "$0")"

echo "Setting up Stock Analyzer..."

python -m venv .venv

if [ -f .venv/Scripts/activate ]; then
    source .venv/Scripts/activate
else
    source .venv/bin/activate
fi

python -m pip install -r requirements-dev.txt

echo "Setup completed successfully!"
