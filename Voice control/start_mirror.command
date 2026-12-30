#!/bin/zsh
set -e
cd -- "${0:A:h}"
if [[ ! -x .venv/bin/python ]]; then
    python3 -m venv .venv
fi
if [[ ! -f .venv/mirror-dependencies-installed ]]; then
    .venv/bin/python -m pip install faster-whisper sounddevice
    touch .venv/mirror-dependencies-installed
fi
exec .venv/bin/python mirror_voice.py
