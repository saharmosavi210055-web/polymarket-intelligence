import json

with open("data/markets.json", "r", encoding="utf-8") as f:
    markets = json.load(f)

clean_markets = []

for market in markets:

    if isinstance(market, dict):
        clean_markets.append(market)

print("Before:", len(markets))
print("After :", len(clean_markets))

with open("data/markets_clean.json", "w", encoding="utf-8") as f:
    json.dump(clean_markets, f)

print("Saved.")