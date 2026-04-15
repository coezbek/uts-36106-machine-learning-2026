#!/usr/bin/env bash
# Copy AT1 deliverables to a staging dir with submission names, then zip.
# Usage: bash package.sh
set -euo pipefail
cd "$(dirname "$0")"

STUDENT_ID="26239780"
STAGING="submission"
ZIP="36106-AT1-${STUDENT_ID}.zip"

declare -A RENAME=(
    [36106_26AU_AT1_student_id_a_EDA]="36106-AT1-${STUDENT_ID}-a-EDA"
    [36106_26AU_AT1_student_id_b_Preparation]="36106-AT1-${STUDENT_ID}-b-Preparation"
    [36106_26AU_AT1_student_id_c_Baseline]="36106-AT1-${STUDENT_ID}-c-Baseline"
    [36106_26AU_AT1_student_id_d_experiment_1]="36106-AT1-${STUDENT_ID}-d-experiment_1"
    [36106_26AU_AT1_student_id_e_experiment_2]="36106-AT1-${STUDENT_ID}-e-experiment_2"
    [36106_26AU_AT1_student_id_f_experiment_3]="36106-AT1-${STUDENT_ID}-f-experiment_3"
)

REPORT_SRC="36106-26AU-AT1-student_id-z-project_report.docx"
REPORT_DST="36106-AT1-${STUDENT_ID}-z-project_report.docx"

echo "=== Preparing ${STAGING}/ ==="
rm -rf "$STAGING"
mkdir "$STAGING"

for src in "${!RENAME[@]}"; do
    dst="${RENAME[$src]}"
    for ext in ipynb pdf; do
        if [ -f "${src}.${ext}" ]; then
            cp "${src}.${ext}" "${STAGING}/${dst}.${ext}"
            echo "  ${src}.${ext} -> ${STAGING}/${dst}.${ext}"
        fi
    done
done

if [ -f "$REPORT_SRC" ]; then
    cp "$REPORT_SRC" "${STAGING}/${REPORT_DST}"
    echo "  ${REPORT_SRC} -> ${STAGING}/${REPORT_DST}"
fi

echo "=== Creating ${ZIP} ==="
rm -f "$ZIP"
(cd "$STAGING" && zip -r "../${ZIP}" .)

echo "=== Done: ${ZIP} ==="
zip -sf "$ZIP"
