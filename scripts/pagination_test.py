import requests

url = "https://gamma-api.polymarket.com/markets?limit=100"

markets = requests.get(url).json()

print("Markets:", len(markets))