#!/usr/bin/env bash
# Convert AT3 notebooks to/from Jupytext and generate PDFs.
# Usage:
#   bash notebook.sh to-py
#   bash notebook.sh to-ipynb
#   bash notebook.sh pdf
set -euo pipefail
cd "$(dirname "$0")"

ACTION="${1:-to-py}"

ORDERED=(
    orig/36106-26AU-AT3-26239780-SC-1-eda-store
    orig/36106-26AU-AT3-26239780-SC-2-eda-product
    orig/36106-26AU-AT3-26239780-SC-3-eda-product_sub_category
    orig/36106-26AU-AT3-26239780-SC-4-eda-product_category
)

case "$ACTION" in
    exec)
        echo "=== Executing notebooks in place ==="
        for nb in "${ORDERED[@]}"; do
            echo "  exec: ${nb}.ipynb"
            uv run jupyter nbconvert --to notebook --execute --inplace \
                --ExecutePreprocessor.timeout=1800 "${nb}.ipynb"
            python3 ../AT2/strip_nb_metadata.py "${nb}.ipynb"
        done
        ;;
    to-py)
        echo "=== Converting notebooks to Jupytext ==="
        for nb in "${ORDERED[@]}"; do
            uv run jupytext --to py:percent "${nb}.ipynb" --output "${nb}.py"
            echo "  synced: ${nb}.py"
        done
        ;;
    to-ipynb)
        echo "=== Converting Jupytext files to notebooks ==="
        for nb in "${ORDERED[@]}"; do
            if [ -f "${nb}.ipynb" ]; then
                uv run jupytext --update --to notebook "${nb}.py" --output "${nb}.ipynb"
            else
                uv run jupytext --to notebook "${nb}.py" --output "${nb}.ipynb"
            fi
            python3 ../AT2/strip_nb_metadata.py "${nb}.ipynb"
            echo "  synced: ${nb}.ipynb"
        done
        ;;
    pdf)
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
    page.wait_for_timeout(5000)
    page.pdf(
        path=dst,
        format="A4",
        landscape=True,
        print_background=True,
        scale=0.7,
        margin={
            "top": "0.3cm",
            "bottom": "0.3cm",
            "left": "0.3cm",
            "right": "0.3cm",
        },
    )
    browser.close()
PYEOF
            rm "${nb}.html"
        done
        ;;
    *)
        echo "Usage: bash notebook.sh [exec|to-py|to-ipynb|pdf]" >&2
        exit 1
        ;;
esac

echo "=== Done ==="
