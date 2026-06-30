import requests

url = "https://gamma-api.polymarket.com/markets"

markets = requests.get(url).json()

print("\nTOP 10 BY 24H VOLUME\n")
print("=" * 100)

markets = sorted(
    markets,
    key=lambda x: float(x.get("volume24hr", 0)),
    reverse=True
)

for i, market in enumerate(markets[:10], start=1):

    print(f"{i}. {market['question']}")

    print(f"24h Volume: ${market.get('volume24hr',0):,.0f}")

    print(f"Total Volume: ${float(market.get('volume',0)):,.0f}")

    print("-"*100)