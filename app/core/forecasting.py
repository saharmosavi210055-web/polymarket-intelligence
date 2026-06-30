def forecast(score):

    if score >= 80:
        return "Very Strong Outlook"

    if score >= 60:
        return "Strong Outlook"

    if score >= 40:
        return "Positive Outlook"

    if score >= 20:
        return "Neutral Outlook"

    return "Weak Outlook"