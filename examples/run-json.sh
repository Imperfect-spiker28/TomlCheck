#!/usr/bin/env bash
set -euo pipefail
echo 'Running TomlCheck checks'
pytest -q
