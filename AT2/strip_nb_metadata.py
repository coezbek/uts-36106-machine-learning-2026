"""Strip jupytext/execution metadata from all .ipynb files in the current directory."""
import glob
import json
import sys

paths = sys.argv[1:] or sorted(glob.glob("*.ipynb"))
for path in paths:
    with open(path) as f:
        nb = json.load(f)
    for cell in nb["cells"]:
        metadata = cell.get("metadata", {})
        metadata.pop("execution", None)
        metadata.pop("lines_to_next_cell", None)
    with open(path, "w") as f:
        json.dump(nb, f, indent=1, ensure_ascii=False)
    print(f"  stripped: {path}")
