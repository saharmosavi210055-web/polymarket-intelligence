import json

with open("data/markets.json", "r", encoding="utf-8") as f:
    markets = json.load(f)

bad_records = 0
missing_questions = 0
missing_volume = 0

ids = []
questions = []

for market in markets:

    if not isinstance(market, dict):
        bad_records += 1
        continue

    if not market.get("question"):
        missing_questions += 1

    if not market.get("volume"):
        missing_volume += 1

    ids.append(market.get("id"))
    questions.append(market.get("question"))

duplicate_ids = len(ids) - len(set(ids))
duplicate_questions = len(questions) - len(set(questions))

print("\nDATA QUALITY REPORT")
print("=" * 50)

print("Total Markets:", len(markets))
print("Bad Records:", bad_records)
print("Missing Questions:", missing_questions)
print("Missing Volume:", missing_volume)
print("Duplicate IDs:", duplicate_ids)
print("Duplicate Questions:", duplicate_questions)