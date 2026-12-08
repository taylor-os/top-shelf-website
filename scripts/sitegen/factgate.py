"""Fact gate: runs platter.factcheck over every page plus llms.txt against the Top Shelf facts file.
Exit 0 clean, 1 if any run found violations, 2 if any run was inconclusive (never a pass). Run: python scripts/sitegen/factgate.py"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # so `python scripts/sitegen/factgate.py` works
from sitegen import build, check  # noqa: E402

FACTS = r"C:\Users\taylo\Agentic-OS\vault\platter\facts\top-shelf-business-solutions.json"
CWD = r"C:\Users\taylo\Ledger Pro\docs\taylor-os"


def main():
    worst = 0
    for rel in check.page_paths() + ["llms.txt"]:
        r = subprocess.run([sys.executable, "-m", "platter.factcheck", str(build.ROOT / rel), FACTS],
                           cwd=CWD, capture_output=True, text=True)
        out = (r.stdout + r.stderr).strip()
        print(f"[{r.returncode}] {rel}" + (f"\n{out}" if r.returncode else ""))
        if r.returncode == 1:
            worst = 2 if worst == 2 else 1
        elif r.returncode != 0:
            worst = 2  # exit 2 or anything unexpected: inconclusive, never a pass
    print("FACT GATE:", {0: "clean", 1: "VIOLATIONS", 2: "INCONCLUSIVE"}[worst])
    return worst


if __name__ == "__main__":
    sys.exit(main())
