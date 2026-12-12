"""Run all 6 tasks one after another:  python run_all.py"""
import subprocess
import sys
from pathlib import Path

root = Path(__file__).parent
for folder in sorted(p for p in root.iterdir() if p.is_dir() and p.name[:2].isdigit()):
    subprocess.run([sys.executable, "main.py"], cwd=folder, check=True)
    print("\n" + "-" * 60 + "\n")
print("All 6 tasks ran successfully.")
