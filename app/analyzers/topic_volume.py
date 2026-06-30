import json
import pandas as pd

with open("data/markets.json", "r", encoding="utf-8") as f:
    markets = json.load(f)

TOPICS = {
    "Politics": [
        "election", "president", "presidential",
        "governor", "senate", "democrat",
        "democratic", "republican",
        "trump", "vote"
    ],

    "Crypto": [
        "bitcoin", "ethereum",
        "token", "crypto",
        "airdrop"
    ],

    "AI": [
        "openai", "gpt",
        "claude", "gemini",
        "ai", "model"
    ],

    "Sports": [
        "fifa",
        "world cup",
        "champion",
        "ballon"
    ],

    "Geopolitics": [
        "ukraine",
        "russia",
        "putin",
        "china",
        "taiwan",
        "israel"
    ]
}

results = {topic: 0 for topic in TOPICS}
results["Other"] = 0

for market in markets:

    if not isinstance(market, dict):
        continue

    question = str(
        market.get("question", "")
    ).lower()

    try:
        volume = float(
            market.get("volume", 0)
        )
    except:
        volume = 0

    matched = False

    for topic, keywords in TOPICS.items():

        for keyword in keywords:

            if keyword in question:
                results[topic] += volume
                matched = True
                break

        if matched:
            break

    if not matched:
        results["Other"] += volume


print("\nTOPIC VOLUME\n")
print("=" * 60)

for topic, volume in sorted(
    results.items(),
    key=lambda x: x[1],
    reverse=True
):

    print(f"{topic:<15} ${volume:,.0f}")


# -----------------------------
# Save CSV for Dashboard
# -----------------------------

topic_df = pd.DataFrame(
    sorted(
        results.items(),
        key=lambda x: x[1],
        reverse=True
    ),
    columns=["Topic", "Volume"]
)

topic_df.to_csv(
    "data/topic_distribution.csv",
    index=False
)

print("\nSaved data/topic_distribution.csv")