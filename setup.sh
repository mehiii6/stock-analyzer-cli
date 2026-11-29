#!/usr/bin/env bash

set -e

cd "$(dirname "$0")"

echo "Setting up Stock Analyzer..."

if [ ! -f .venv/pyvenv.cfg ]; then
    echo "Creating virtual environment..."
    python -m venv .venv
else
    echo "Virtual environment already exists."
fi

if [ -f .venv/Scripts/activate ]; then
    source .venv/Scripts/activate
else
    source .venv/bin/activate
fi

python -m pip install -r requirements-dev.txt

echo "Setup completed successfully!"
