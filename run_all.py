
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

scripts = [
    "pipeline.py",
    "run_sql.py",
    "draft_note.py",
]

for script in scripts:
    script_path = BASE_DIR / script

    print(f"\n{'=' * 60}")
    print(f"Running {script}")
    print(f"{'=' * 60}")

    result = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=BASE_DIR
    )

    if result.returncode != 0:
        print(f"\nERROR: {script} failed.")
        sys.exit(result.returncode)

print("\nAll project stages completed successfully.")
