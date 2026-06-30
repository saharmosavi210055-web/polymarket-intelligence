import json
import re
from collections import Counter

print("Loading markets...")

with open("data/markets.json", "r", encoding="utf-8") as f:
    markets = json.load(f)

print(f"Markets Loaded: {len(markets)}")

words = []

stop_words = {
    "will","the","and","for","with","from","into","than",
    "before","after","during","between","under","over",
    "what","when","where","which","who",
    "his","her","their","our","your",
    "that","this","these","those",
    "are","was","were","been","being",
    "have","has","had",
    "not","yes","no",
    "can","could","should","would",
    "about","into","onto","upon",
    "win","wins"
}

for market in markets:

    if not isinstance(market, dict):
        continue

    question = str(market.get("question", ""))

    tokens = re.findall(r"[a-zA-Z]+", question.lower())

    for token in tokens:

        if len(token) < 3:
            continue

        if token in stop_words:
            continue

        words.append(token)

counter = Counter(words)

print("\nTOP 100 WORDS")
print("=" * 60)

for word, count in counter.most_common(100):

    print(f"{word:<20} {count}")