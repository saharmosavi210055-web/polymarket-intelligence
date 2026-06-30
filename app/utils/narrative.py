from typing import List, Dict


def get_matching_markets(markets: List[Dict], keywords: List[str]) -> List[Dict]:
    """
    Return all markets matching any keyword.
    """

    results = []

    keywords = [k.lower() for k in keywords]

    for market in markets:

        text = " ".join(
            str(market.get(field, ""))
            for field in [
                "question",
                "title",
                "description",
                "slug"
            ]
        ).lower()

        if any(keyword in text for keyword in keywords):
            results.append(market)

    return results