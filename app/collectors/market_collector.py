import requests
import json
import time
from pathlib import Path

DATA_FILE = "data/markets.json"
STATE_FILE = "data/collector_state.json"

LIMIT = 100


def load_state():
    if Path(STATE_FILE).exists():
        with open(STATE_FILE, "r") as f:
            return json.load(f)

    return {"offset": 0}


def save_state(offset):
    with open(STATE_FILE, "w") as f:
        json.dump({"offset": offset}, f)


def save_markets(markets):
    with open(
        DATA_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            markets,
            f,
            ensure_ascii=False
        )


def run():

    state = load_state()

    offset = state["offset"]

    all_markets = []

    session = requests.Session()

    print(f"Starting from offset {offset}")

    while True:

        try:

            url = (
                f"https://gamma-api.polymarket.com/markets"
                f"?limit={LIMIT}&offset={offset}"
            )

            print(f"Fetching offset {offset}")

            response = session.get(
                url,
                timeout=30
            )

            markets = response.json()

            if len(markets) == 0:

                print("No more markets found.")
                break

            all_markets.extend(markets)

            offset += LIMIT

            if offset % 1000 == 0:

                save_markets(all_markets)

                save_state(offset)

                print(
                    f"Checkpoint saved | "
                    f"Markets: {len(all_markets)}"
                )

            time.sleep(0.5)

        except Exception as e:

            print("\nERROR:")
            print(e)

            save_markets(all_markets)

            save_state(offset)

            print("Progress saved.")

            break

    save_markets(all_markets)

    save_state(offset)

    print(
        f"\nFinished.\n"
        f"Collected Markets: {len(all_markets)}"
    )


if __name__ == "__main__":
    run()