import json
from collections import Counter
import re

with open("data/markets_clean.json", "r", encoding="utf-8") as f:
    markets = json.load(f)

words = []

stop_words = {
    "will","the","a","an","by","before","after","of","to","in",
    "on","for","and","or","be","is","are","if","at","with",
    "than","who","what","when","where","which"
}

for market in markets:

    question = market.get("question", "").lower()

    tokens = re.findall(r"\b[a-z]+\b", question)

    for token in tokens:

        if len(token) < 4:
            continue

        if token in stop_words:
            continue

        words.append(token)

counter = Counter(words)

print("\nTOP NARRATIVES")
print("=" * 60)

for word, count in counter.most_common(100):
    print(f"{word:<20} {count}")