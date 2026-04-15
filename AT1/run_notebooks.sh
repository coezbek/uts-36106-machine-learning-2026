#!/usr/bin/env bash
# Run all AT1 notebooks, strip execution metadata, sync to .py, generate PDFs.
# Usage: bash run_notebooks.sh
set -euo pipefail
cd "$(dirname "$0")"

TIMEOUT=600
# 
ORDERED=(
    36106_26AU_AT1_student_id_b_Preparation
    36106_26AU_AT1_student_id_a_EDA
    36106_26AU_AT1_student_id_c_Baseline
    36106_26AU_AT1_student_id_d_experiment_1
    36106_26AU_AT1_student_id_e_experiment_2
    36106_26AU_AT1_student_id_f_experiment_3
)
# 
# --- Execute ---
# echo "=== Executing notebooks ==="
# for nb in "${ORDERED[@]}"; do
#     echo "  running ${nb}..."
#     uv run jupyter nbconvert --to notebook --execute --inplace \
#         --ExecutePreprocessor.timeout=$TIMEOUT \
#         "${nb}.ipynb"
# done
# 
# # --- Strip execution timing metadata ---
# echo "=== Stripping execution metadata ==="
# python3 - <<'EOF'
# import json, glob
# for path in sorted(glob.glob("*.ipynb")):
#     with open(path) as f:
#         nb = json.load(f)
#     for cell in nb["cells"]:
#         cell.get("metadata", {}).pop("execution", None)
#         cell.get("metadata", {}).pop("lines_to_next_cell", None)
#     with open(path, "w") as f:
#         json.dump(nb, f, indent=1, ensure_ascii=False)
#     print(f"  stripped: {path}")
# EOF
# 
# # --- Sync to .py ---
# echo "=== Syncing to .py ==="
# for nb in "${ORDERED[@]}"; do
#     uv run jupytext --to py:percent "${nb}.ipynb" --output "${nb}.py"
#     echo "  synced: ${nb}.py"
# done
# 
# # --- Fix blank lines (PEP8 E303) ---
# echo "=== Fixing blank lines ==="
# uvx autopep8 --select=E303 --in-place "${ORDERED[@]/%/.py}"
# echo "  done"

# --- Generate PDFs (HTML -> playwright -> PDF so display() objects render) ---
echo "=== Generating PDFs ==="
for nb in "${ORDERED[@]}"; do
    echo "  html: ${nb}.html"
    uv run jupyter nbconvert --to html "${nb}.ipynb" --output "${nb}.html"
    echo "  pdf:  ${nb}.pdf"
    uv run python3 - "$(pwd)/${nb}.html" "$(pwd)/${nb}.pdf" <<'PYEOF'
import sys
from playwright.sync_api import sync_playwright
src, dst = sys.argv[1], sys.argv[2]
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto(f"file://{src}")
    page.wait_for_timeout(5000)   # wait for Vega/Altair JS to render
    page.pdf(path=dst, format="A4", landscape=True, print_background=True, scale=0.7,
             margin={"top": "0.3cm", "bottom": "0.3cm",
                     "left": "0.3cm", "right": "0.3cm"})
    browser.close()
PYEOF
    rm "${nb}.html"
done

echo "=== Done ==="
