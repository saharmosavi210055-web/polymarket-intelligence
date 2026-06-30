def market_share(volume, total_volume):

    if total_volume == 0:
        return 0

    return volume / total_volume


def market_breadth(markets, total_markets):

    if total_markets == 0:
        return 0

    return markets / total_markets