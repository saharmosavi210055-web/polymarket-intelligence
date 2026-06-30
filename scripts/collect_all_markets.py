import requests
import json
import time

all_markets = []

offset = 0
limit = 100

session = requests.Session()

while True:

    try:

        url = f"https://gamma-api.polymarket.com/markets?limit={limit}&offset={offset}"

        print(f"Fetching offset {offset}")

        response = session.get(
            url,
            timeout=30
        )

        markets = response.json()

        if len(markets) == 0:
            break

        all_markets.extend(markets)

        offset += limit

        time.sleep(0.5)

    except Exception as e:

        print("\nERROR:")
        print(e)

        print("Retrying in 10 seconds...\n")

        time.sleep(10)

print("\nTotal Markets:", len(all_markets))

with open(
    "data/all_markets.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        all_markets,
        f,
        ensure_ascii=False
    )

print("Saved!")