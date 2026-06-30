import json

with open("data/markets.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print(type(data))

if isinstance(data, list):
    print("Length:", len(data))
    print("First item type:", type(data[0]))
    print("First item:")
    print(data[0])

elif isinstance(data, dict):
    print("Keys:")
    print(list(data.keys())[:10])