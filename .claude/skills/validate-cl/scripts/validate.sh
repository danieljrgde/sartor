#!/usr/bin/env bash
set -euo pipefail

# Thin wrapper: runs src/validate_cl/main.py under the project's uv venv
exec uv run python src/validate_cl/main.py "$@"
