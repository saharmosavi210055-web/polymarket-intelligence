import requests
import json

url = "https://gamma-api.polymarket.com/markets"

markets = requests.get(url).json()

market = markets[0]

print("\nFIELDS:\n")

for key in market.keys():
    print(key)