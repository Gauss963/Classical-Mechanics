"""Build the reference edition. Run Tectonic twice with the same intermediate files."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
for pass_number in (1, 2):
    print(f"Full book, pass {pass_number}/2", flush=True)
    subprocess.run(["tectonic", "--keep-logs", "--keep-intermediates", "main.tex"],
                   cwd=root, check=True)
for script in ("proofs.py", "check.py"):
    subprocess.run([sys.executable, "tools/" + script], cwd=root, check=True)
