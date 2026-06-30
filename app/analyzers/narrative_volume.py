import json

with open("data/markets_clean.json", "r", encoding="utf-8") as f:
    markets = json.load(f)

from app.config.narratives import NARRATIVES

results = {}

for name in narratives:

    results[name] = {
        "markets": 0,
        "volume": 0
    }

for market in markets:

    question = market.get("question", "").lower()

    volume = float(market.get("volumeNum", 0))

    for narrative, keywords in narratives.items():

        if any(word in question for word in keywords):

            results[narrative]["markets"] += 1
            results[narrative]["volume"] += volume

for narrative, data in sorted(
    results.items(),
    key=lambda x: x[1]["volume"],
    reverse=True
):

    print()
    print(narrative)
    print("-" * 40)
    print("Markets:", data["markets"])
    print("Volume : ${:,.0f}".format(data["volume"]))