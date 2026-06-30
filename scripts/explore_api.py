import requests

urls = [
    "https://gamma-api.polymarket.com/markets?limit=100",
    "https://gamma-api.polymarket.com/markets?limit=100&offset=100",
    "https://gamma-api.polymarket.com/markets?limit=100&offset=200",
]

for url in urls:

    markets = requests.get(url).json()

    print("\n")
    print(url)
    print("Markets:", len(markets))

    if len(markets) > 0:
        print("First Market:")
        print(markets[0]["question"])