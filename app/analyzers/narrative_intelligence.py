import pandas as pd

# =====================================================
# Load Data
# =====================================================

ranking = pd.read_csv("data/narrative_ranking.csv")
momentum = pd.read_csv("data/narrative_momentum.csv")
acceleration = pd.read_csv("data/narrative_acceleration.csv")

# =====================================================
# Merge
# =====================================================

df = ranking.copy()
df = df.fillna(0)

# =====================================================
# Fix duplicated columns
# =====================================================

for col in [
    "Markets",
    "Volume",
    "24h Volume",
    "Momentum (%)"
]:

    if col not in df.columns:

        if f"{col}_mom" in df.columns:
            df[col] = df[f"{col}_mom"]

# =====================================================
# Debug
# =====================================================

print("\nColumns:")
print(df.columns.tolist())

# =====================================================
# Trend
# =====================================================

def classify_trend(momentum, acceleration):

    if momentum >= 2 and acceleration >= 1.5:
        return "Strong Bullish"

    if momentum >= 1 and acceleration >= 1:
        return "Bullish"

    if momentum >= 0.5:
        return "Neutral"

    return "Bearish"

# =====================================================
# Risk
# =====================================================

def classify_risk(acceleration):

    if acceleration >= 2:
        return "High"

    if acceleration >= 1:
        return "Medium"

    return "Low"

# =====================================================
# Forecast
# =====================================================

def forecast(score):

    if score >= 60:
        return "Likely to remain dominant."

    if score >= 40:
        return "Expected to stay relevant."

    if score >= 20:
        return "Moderate outlook."

    return "Weak outlook."

# =====================================================
# Drivers
# =====================================================

def build_drivers(row):

    drivers = []

    if row["Momentum (%)"] >= 2:
        drivers.append("High momentum")

    elif row["Momentum (%)"] >= 1:
        drivers.append("Positive momentum")

    if row["Acceleration"] >= 1.5:
        drivers.append("Strong acceleration")

    elif row["Acceleration"] >= 1:
        drivers.append("Stable acceleration")

    if row["Markets"] >= 150:
        drivers.append("Large market coverage")

    elif row["Markets"] >= 50:
        drivers.append("Healthy market coverage")

    if row["Volume"] >= 100_000_000:
        drivers.append("High trading volume")

    return ", ".join(drivers)

# =====================================================
# Confidence
# =====================================================

def confidence_score(row):

    score = 0

    score += row["Score"] * 0.50
    score += min(row["Momentum (%)"] * 20, 100) * 0.25
    score += min(row["Acceleration"] * 40, 100) * 0.25

    return round(score, 1)

# =====================================================
# Alert
# =====================================================

def alert_level(row):

    if row["Momentum (%)"] >= 3 and row["Acceleration"] >= 1.5:
        return "🔥 Narrative Explosion"

    if row["Momentum (%)"] >= 2:
        return "🚀 Momentum Spike"

    if row["Acceleration"] >= 2:
        return "⚡ Acceleration Spike"

    if row["Score"] >= 60:
        return "🟢 Strong Narrative"

    if row["Score"] >= 30:
        return "🟡 Watch"

    return "⚪ Normal"

# =====================================================
# Capital Flow
# =====================================================

def capital_flow(row):

    if row["Momentum (%)"] >= 2:
        return "Capital Flowing IN"

    if row["Momentum (%)"] < 0.5:
        return "Capital Flowing OUT"

    return "Neutral Flow"

# =====================================================
# Intelligence
# =====================================================

rows = []

print("\nNARRATIVE INTELLIGENCE")
print("=" * 90)

for _, row in df.iterrows():

    trend = classify_trend(
        row["Momentum (%)"],
        row["Acceleration"]
    )

    risk = classify_risk(
        row["Acceleration"]
    )

    prediction = forecast(
        row["Score"]
    )

    drivers = build_drivers(
        row
    )

    confidence = confidence_score(
        row
    )

    alert = alert_level(
        row
    )

    flow = capital_flow(
        row
    )

    rows.append({

        "Narrative": row["Narrative"],
        "Rank": row["Rank"],
        "Score": row["Score"],
        "Trend": trend,
        "Risk": risk,
        "Momentum (%)": row["Momentum (%)"],
        "Acceleration": row["Acceleration"],
        "Confidence": confidence,
        "Alert": alert,
        "Capital Flow": flow,
        "Forecast": prediction,
        "Drivers": drivers

    })

    print("=" * 70)
    print(row["Narrative"])
    print("=" * 70)

    print(f"Score        : {row['Score']:.2f}")
    print(f"Trend        : {trend}")
    print(f"Momentum     : {row['Momentum (%)']:.2f}%")
    print(f"Acceleration : {row['Acceleration']:.2f}x")
    print(f"Confidence   : {confidence}")
    print(f"Alert        : {alert}")
    print(f"Capital Flow : {flow}")
    print(f"Markets      : {int(row['Markets'])}")
    print(f"Volume       : ${row['Volume']:,.0f}")
    print(f"Drivers      : {drivers}")
    print(f"Forecast     : {prediction}")

# =====================================================
# Save
# =====================================================

intelligence = pd.DataFrame(rows)

intelligence.to_csv(
    "data/narrative_intelligence.csv",
    index=False
)

print("\nSaved: data/narrative_intelligence.csv")