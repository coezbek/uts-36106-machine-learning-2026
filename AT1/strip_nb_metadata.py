"""Strip jupytext/execution metadata from all .ipynb files in the current directory."""
import json, glob, sys

paths = sys.argv[1:] or sorted(glob.glob("*.ipynb"))
for path in paths:
    with open(path) as f:
        nb = json.load(f)
    for cell in nb["cells"]:
        m = cell.get("metadata", {})
        m.pop("execution", None)
        m.pop("lines_to_next_cell", None)
    with open(path, "w") as f:
        json.dump(nb, f, indent=1, ensure_ascii=False)
    print(f"  stripped: {path}")
