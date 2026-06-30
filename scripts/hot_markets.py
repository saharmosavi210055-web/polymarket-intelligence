import requests

url = "https://gamma-api.polymarket.com/markets?limit=100"

markets = requests.get(url).json()

for market in markets:

    volume = float(market.get("volume", 0))
    liquidity = float(market.get("liquidity", 0))
    volume24 = float(market.get("volume24hr", 0))

    score = (
        volume * 0.2 +
        liquidity * 0.3 +
        volume24 * 0.5
    )

    market["score"] = score

markets = sorted(
    markets,
    key=lambda x: x["score"],
    reverse=True
)

print("\n🔥 HOT MARKETS 🔥\n")

for i, market in enumerate(markets[:15], start=1):

    print(f"{i}. {market['question']}")

    print(f"Score: {market['score']:,.0f}")

    print()