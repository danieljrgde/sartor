#!/usr/bin/env bash
set -euo pipefail

job_title="$1"
company_name="$2"
job_description="$3"

out_dir="job-applications/${company_name}/${job_title}"
mkdir -p "$out_dir"

cat > "$out_dir/metadata.md" <<EOF
# ${job_title} @ ${company_name}

## Job Description

${job_description}
EOF
