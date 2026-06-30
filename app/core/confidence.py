def confidence(row):

    score = 0

    score += min(row["Score"], 100) * 0.50

    score += min(row["Momentum (%)"] * 20, 100) * 0.25

    score += min(row["Acceleration"] * 40, 100) * 0.25

    return round(min(score, 100), 1)