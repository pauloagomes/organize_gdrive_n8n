#!/usr/bin/env bash
# Run this to create a venv and install dependencies
cd "$(dirname "$0")/.."
python3 -m venv .venv || python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
