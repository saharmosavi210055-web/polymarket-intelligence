import json
import csv

with open("data/markets.json", "r", encoding="utf-8") as f:
    markets = json.load(f)

markets = [m for m in markets if isinstance(m, dict)]

from app.config.narratives import NARRATIVES

results = []

for name, keywords in narratives.items():

    total_volume = 0
    total_24h = 0
    count = 0

    for market in markets:

        question = market.get("question", "").lower()

        if any(k in question for k in keywords):

            total_volume += float(market.get("volumeNum", 0))
            total_24h += float(market.get("volume24hr", 0))
            count += 1

    momentum = 0

    if total_volume > 0:
        momentum = (total_24h / total_volume) * 100

    results.append([
        name,
        count,
        round(total_volume, 2),
        round(total_24h, 2),
        round(momentum, 4)
    ])

with open("narrative_momentum.csv", "w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)

    writer.writerow([
        "Narrative",
        "Markets",
        "Volume",
        "24h Volume",
        "Momentum %"
    ])

    writer.writerows(results)

print("Saved: narrative_momentum.csv")