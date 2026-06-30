import requests

url = "https://gamma-api.polymarket.com/markets?limit=100"

markets = requests.get(url).json()

results = []

for market in markets:

    volume = float(market.get("volume", 0))
    volume24 = float(market.get("volume24hr", 0))

    if volume < 10000:
        continue

    score = volume24 / volume

    results.append({
        "question": market["question"],
        "score": score,
        "volume": volume,
        "volume24": volume24
    })

results = sorted(
    results,
    key=lambda x: x["score"],
    reverse=True
)

print("\n🔥 EMERGING MARKETS 🔥\n")

for item in results[:20]:

    print(item["question"])

    print(f"Signal Score: {item['score']:.2%}")

    print(f"24h Volume: ${item['volume24']:,.0f}")

    print(f"Total Volume: ${item['volume']:,.0f}")

    print("-"*80)