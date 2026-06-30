import json

from app.config.narratives import NARRATIVES


def load_markets():

    with open(
        "data/markets.json",
        "r",
        encoding="utf-8"
    ) as f:

        markets = json.load(f)

    return [

        m

        for m in markets

        if isinstance(m, dict)

    ]


def find_narrative(question):

    q = question.lower()

    for narrative, keywords in NARRATIVES.items():

        if any(k in q for k in keywords):

            return narrative

    return None


def safe_float(value):

    try:
        return float(value)

    except:
        return 0.0