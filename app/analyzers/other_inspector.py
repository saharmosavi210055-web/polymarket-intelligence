import json

with open("data/markets.json", "r", encoding="utf-8") as f:
    markets = json.load(f)

TOPICS = {
    "Politics": [
        "election","president","presidential",
        "governor","senate","democrat",
        "democratic","republican","nominee",
        "trump","vote","voting"
    ],

    "Crypto": [
        "bitcoin","ethereum","token",
        "crypto","fdv","airdrop",
        "coin","blockchain"
    ],

    "AI": [
        "openai","gpt","claude",
        "gemini","ai","model","llm"
    ],

    "Sports": [
        "fifa","world cup",
        "champion","nba",
        "nfl","ballon","cup"
    ],

    "Geopolitics": [
        "israel","ukraine",
        "russia","putin",
        "zelenskyy","china",
        "taiwan","war"
    ],

    "Economy": [
        "fed","inflation",
        "ipo","interest rate",
        "recession","economy"
    ],

    "Entertainment": [
        "album","movie",
        "actor","actress",
        "music","netflix",
        "gta"
    ]
}

print("\nOTHER MARKETS SAMPLE\n")

count = 0

for market in markets:

    if not isinstance(market, dict):
        continue

    question = market.get("question", "").lower()

    matched = False

    for keywords in TOPICS.values():

        if any(k in question for k in keywords):
            matched = True
            break

    if not matched:

        print(market.get("question"))

        count += 1

        if count >= 50:
            break