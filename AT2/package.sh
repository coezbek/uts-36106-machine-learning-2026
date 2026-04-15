#!/usr/bin/env bash
# Copy AT2 deliverables to a staging dir, then zip the submission.
# Usage: bash package.sh
set -euo pipefail
cd "$(dirname "$0")"

STAGING="submission"
ZIP="36106-AT2-26239780-artefacts.zip"

DELIVERABLES=(
    36106-AT2-26239780-a-EDA
    36106-AT2-26239780-b-Preparation
    36106-AT2-26239780-c-Baseline
    36106-AT2-26239780-d-experiment-1
    36106-AT2-26239780-e-experiment-2
    36106-AT2-26239780-f-experiment-3
    36106-AT2-26239780-g-experiment-4
)

REPORT="36106-AT2-26239780-z-report.docx"

echo "=== Preparing ${STAGING}/ ==="
rm -rf "$STAGING"
mkdir "$STAGING"

for stem in "${DELIVERABLES[@]}"; do
    for ext in ipynb pdf; do
        if [ -f "${stem}.${ext}" ]; then
            cp "${stem}.${ext}" "${STAGING}/${stem}.${ext}"
            echo "  ${stem}.${ext} -> ${STAGING}/${stem}.${ext}"
        fi
    done
done

if [ -f "$REPORT" ]; then
    cp "$REPORT" "${STAGING}/${REPORT}"
    echo "  ${REPORT} -> ${STAGING}/${REPORT}"
fi

echo "=== Creating ${ZIP} ==="
rm -f "$ZIP"
(cd "$STAGING" && zip -r "../${ZIP}" . >/dev/null)

echo "=== Done: ${ZIP} ==="
zip -sf "$ZIP"
