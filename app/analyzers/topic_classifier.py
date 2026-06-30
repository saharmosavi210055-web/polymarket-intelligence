import json

with open("data/markets_clean.json", "r", encoding="utf-8") as f:
    markets = json.load(f)

TOPICS = {
    "Politics": [
        "election",
        "president",
        "presidential",
        "governor",
        "senate",
        "democrat",
        "democratic",
        "republican",
        "nominee",
        "trump",
        "vote",
        "voting"
    ],

    "Crypto": [
        "bitcoin",
        "ethereum",
        "token",
        "crypto",
        "fdv",
        "airdrop",
        "coin",
        "blockchain"
    ],

    "AI": [
        "openai",
        "gpt",
        "claude",
        "gemini",
        "ai",
        "model",
        "llm"
    ],

    "Sports": [
        "fifa",
        "world cup",
        "champion",
        "nba",
        "nfl",
        "ballon",
        "cup"
    ],

    "Geopolitics": [
        "israel",
        "ukraine",
        "russia",
        "putin",
        "zelenskyy",
        "china",
        "taiwan",
        "war"
    ],

    "Economy": [
        "fed",
        "inflation",
        "ipo",
        "interest rate",
        "recession",
        "economy"
    ],

    "Entertainment": [
        "album",
        "movie",
        "actor",
        "actress",
        "music",
        "netflix",
        "gta"
    ]
}

results = {}

for topic in TOPICS:
    results[topic] = 0

results["Other"] = 0

for market in markets:

    if not isinstance(market, dict):
        continue

    question = str(
        market.get("question", "")
    ).lower()

    matched = False

    for topic, keywords in TOPICS.items():

        for keyword in keywords:

            if keyword in question:

                results[topic] += 1
                matched = True
                break

        if matched:
            break

    if not matched:
        results["Other"] += 1

print("\nTOPIC DISTRIBUTION\n")
print("=" * 60)

total = len(markets)

for topic, count in sorted(results.items(),
                           key=lambda x: x[1],
                           reverse=True):

    percent = round((count / total) * 100, 2)

    print(f"{topic:<15} {count:<8} ({percent}%)")