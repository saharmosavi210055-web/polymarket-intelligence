def trend(momentum, acceleration):

    if momentum >= 3 and acceleration >= 1.5:
        return "Explosion"

    if momentum >= 2:
        return "Surging"

    if momentum >= 1:
        return "Bullish"

    if momentum >= 0.5:
        return "Neutral"

    return "Bearish"


def risk(acceleration):

    if acceleration >= 2:
        return "High"

    if acceleration >= 1:
        return "Medium"

    return "Low"


def alert(momentum, acceleration, score):

    if momentum >= 3:
        return "🔥 Explosion"

    if acceleration >= 2:
        return "⚡ Acceleration"

    if score >= 60:
        return "🟢 Strong"

    if score >= 30:
        return "🟡 Watch"

    return "⚪ Normal"