import requests

url = "https://gamma-api.polymarket.com/markets"

markets = requests.get(url).json()

# مرتب سازی بر اساس حجم معاملات
markets = sorted(
    markets,
    key=lambda x: float(x.get("volume", 0)),
    reverse=True
)

print("\nTOP 10 MARKETS BY VOLUME\n")
print("=" * 100)

for i, market in enumerate(markets[:10], start=1):

    question = market["question"]

    volume = float(market.get("volume", 0))

    liquidity = float(market.get("liquidity", 0))

    print(f"{i}. {question}")

    print(f"Volume: ${volume:,.0f}")

    print(f"Liquidity: ${liquidity:,.0f}")

    print("-" * 100)