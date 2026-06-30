from app.utils.text import contains_keyword


def get_matching_markets(markets, keywords):
    """
    Return all markets matching a narrative.
    """

    matched = []

    for market in markets:

        question = str(
            market.get("question", "")
        ).lower()

        if any(
            contains_keyword(question, k)
            for k in keywords
        ):
            matched.append(market)

    return matched