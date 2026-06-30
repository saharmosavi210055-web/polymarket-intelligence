def money(value):

    try:

        value = float(value)

    except:

        return "-"

    if value >= 1_000_000_000:

        return f"${value/1_000_000_000:.2f}B"

    if value >= 1_000_000:

        return f"${value/1_000_000:.2f}M"

    if value >= 1_000:

        return f"${value/1_000:.2f}K"

    return f"${value:.0f}"


def percent(x):

    try:

        return f"{float(x):.2f}%"

    except:

        return "-"


def multiple(x):

    try:

        return f"{float(x):.2f}x"

    except:

        return "-"