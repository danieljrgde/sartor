#!/usr/bin/env bash
set -euo pipefail

# Thin wrapper: runs src/generate_docx/main.py under the project's uv venv
exec uv run python src/generate_docx/main.py "$@"
