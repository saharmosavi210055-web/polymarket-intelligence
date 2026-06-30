import json

with open("data/markets.json", "r", encoding="utf-8") as f:
    markets = json.load(f)

print("Total Markets:", len(markets))