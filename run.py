from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
subprocess.run([sys.executable, "-m", "src.processor"], cwd=root, check=True)
subprocess.run([sys.executable, "app.py"], cwd=root, check=True)
