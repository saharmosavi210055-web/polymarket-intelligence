import requests

url = "https://gamma-api.polymarket.com/markets"

response = requests.get(url)

print("Status Code:", response.status_code)

data = response.json()

print("Number of markets:", len(data))

print("\nFirst market:")

print(data[0])