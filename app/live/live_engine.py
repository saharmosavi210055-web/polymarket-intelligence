import time
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

PIPELINE = ROOT / "app" / "pipeline.py"

REFRESH_SECONDS = 300   # 5 Minutes


def run_pipeline():

    print("=" * 70)
    print("Running Pipeline")
    print("=" * 70)

    subprocess.run(

        [sys.executable, str(PIPELINE)],

        cwd=ROOT

    )


def live():

    print("Live Engine Started")

    while True:

        run_pipeline()

        print(f"Sleeping {REFRESH_SECONDS} seconds...")

        time.sleep(REFRESH_SECONDS)


if __name__ == "__main__":

    live()

