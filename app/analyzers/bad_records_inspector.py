import json

with open("data/markets.json", "r", encoding="utf-8") as f:
    markets = json.load(f)

bad = []

for i, market in enumerate(markets):

    if not isinstance(market, dict):
        bad.append((i, type(market), market))

print("BAD RECORDS:", len(bad))

for item in bad[:50]:
    print(item)