import json

with open("data/markets.json", "r", encoding="utf-8") as f:
    markets = json.load(f)

print("Total:", len(markets))

for i, market in enumerate(markets):

    if not isinstance(market, dict):

        print("\nBAD RECORD FOUND")
        print("Index:", i)
        print("Type:", type(market))
        print("Value:", market)

        break