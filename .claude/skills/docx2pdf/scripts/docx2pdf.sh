#!/usr/bin/env bash
set -euo pipefail

input="$1"
output="$2"

soffice="${SOFFICE_PATH:-C:/Program Files/LibreOffice/program/soffice.exe}"
out_dir="$(dirname "$(realpath "$output")")"

"$soffice" --headless --convert-to pdf --outdir "$out_dir" "$input"

# LibreOffice names output after input; rename if needed
input_pdf="$out_dir/$(basename "${input%.docx}.pdf")"
if [ "$input_pdf" != "$(realpath "$output")" ]; then
    mv "$input_pdf" "$output"
fi
