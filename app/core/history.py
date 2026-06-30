from pathlib import Path
from datetime import datetime
import shutil

import pandas as pd


class HistoryEngine:

    def __init__(self):

        self.today = datetime.now().strftime("%Y-%m-%d")

        self.root = Path("history")

        self.root.mkdir(exist_ok=True)

    # =====================================================
    # Save Snapshot
    # =====================================================

    def save(self, source, folder):

        source = Path(source)

        if not source.exists():
            return

        destination_folder = self.root / folder
        destination_folder.mkdir(parents=True, exist_ok=True)

        destination = destination_folder / f"{self.today}{source.suffix}"

        shutil.copy2(source, destination)

        print(f"✓ Saved -> {destination}")

    # =====================================================
    # Latest Snapshot
    # =====================================================

    def current(self, folder):

        folder = self.root / folder

        if not folder.exists():
            return None

        files = sorted(folder.glob("*"))

        if not files:
            return None

        return files[-1]

    # =====================================================
    # Previous Snapshot
    # =====================================================

    def previous(self, folder):

        folder = self.root / folder

        if not folder.exists():
            return None

        files = sorted(folder.glob("*"))

        if len(files) < 2:
            return None

        return files[-2]

    # =====================================================
    # Ranking Comparison
    # =====================================================

    def compare_rankings(self):

        previous = self.previous("rankings")
        current = self.current("rankings")

        if previous is None or current is None:
            print("No ranking history available.")
            return None

        old = pd.read_csv(previous)
        new = pd.read_csv(current)

        merged = new.merge(

            old,

            on="Narrative",

            suffixes=("_new", "_old")

        )

        merged["Rank Change"] = (
            merged["Rank_old"] -
            merged["Rank_new"]
        )

        merged["Score Change"] = (
            merged["Score_new"] -
            merged["Score_old"]
        ).round(2)

        merged = merged.sort_values(

            "Rank_new"

        )

        return merged[
            [

                "Narrative",

                "Rank_old",
                "Rank_new",

                "Rank Change",

                "Score_old",
                "Score_new",

                "Score Change"

            ]
        ].reset_index(drop=True)

    # =====================================================
    # Cleanup
    # =====================================================

    def cleanup(self, keep_last=30):

        for folder in self.root.iterdir():

            if not folder.is_dir():
                continue

            files = sorted(folder.glob("*"))

            while len(files) > keep_last:

                files[0].unlink()

                files.pop(0)

        print("History cleanup completed.")