import pandas as pd
from pathlib import Path

DATA = Path("data")

# =====================================================
# LOAD
# =====================================================

intel = pd.read_csv(DATA / "intelligence.csv")

alerts = []

# =====================================================
# ALERT ENGINE
# =====================================================

for _, row in intel.iterrows():

    narrative = row["Narrative"]

    score = float(row.get("Score", 0))
    momentum = float(row.get("Momentum (%)", 0))
    acceleration = float(row.get("Acceleration", 0))
    confidence = float(row.get("Confidence", 0))
    risk = float(row.get("Risk", 0))

    signal = str(row.get("Signal", ""))
    forecast = str(row.get("Forecast", ""))
    capital = str(row.get("Capital Flow", ""))

    # --------------------------------------------

    def add(alert, severity, reason):

        alerts.append({

            "Narrative": narrative,
            "Alert": alert,
            "Severity": severity,
            "Reason": reason,

            "Score": round(score,2),
            "Momentum (%)": round(momentum,2),
            "Acceleration": round(acceleration,2),
            "Confidence": round(confidence,1),
            "Risk": round(risk,1)

        })

    # ==================================================
    # EXPLOSION
    # ==================================================

    if momentum >= 2 and acceleration >= 1.5:

        add(
            "🔥 Narrative Explosion",
            "Critical",
            "Momentum and acceleration extremely high."
        )

    # ==================================================
    # BUY SIGNAL
    # ==================================================

    if "BUY" in signal.upper():

        add(
            "🟢 BUY Signal",
            "High",
            "Trading engine generated BUY signal."
        )

    # ==================================================
    # SELL SIGNAL
    # ==================================================

    if "SELL" in signal.upper():

        add(
            "🔴 SELL Signal",
            "High",
            "Trading engine generated SELL signal."
        )

    # ==================================================
    # FORECAST
    # ==================================================

    if "VERY BULLISH" in forecast.upper():

        add(
            "🚀 Very Bullish",
            "High",
            "Forecast engine is strongly bullish."
        )

    elif "BULLISH" in forecast.upper():

        add(
            "📈 Bullish",
            "Medium",
            "Positive forecast."
        )

    elif "BEARISH" in forecast.upper():

        add(
            "📉 Bearish",
            "Medium",
            "Negative forecast."
        )

    # ==================================================
    # CAPITAL
    # ==================================================

    if "STRONG INFLOW" in capital.upper():

        add(
            "💰 Strong Capital Inflow",
            "High",
            "Large capital entering narrative."
        )

    elif "INFLOW" in capital.upper():

        add(
            "💵 Capital Inflow",
            "Medium",
            "Positive money flow."
        )

    elif "OUTFLOW" in capital.upper():

        add(
            "💸 Capital Outflow",
            "Medium",
            "Capital leaving narrative."
        )

    # ==================================================
    # DOMINANCE
    # ==================================================

    if score >= 70:

        add(
            "👑 Dominant Narrative",
            "Medium",
            "Narrative dominates current market."
        )

    # ==================================================
    # MOMENTUM
    # ==================================================

    if momentum >= 2:

        add(
            "⚡ Momentum Spike",
            "Medium",
            "Momentum rising rapidly."
        )

    # ==================================================
    # ACCELERATION
    # ==================================================

    if acceleration >= 2:

        add(
            "🚀 Acceleration Spike",
            "Medium",
            "Acceleration above normal."
        )

    # ==================================================
    # HIGH RISK
    # ==================================================

    if risk >= 70:

        add(
            "⚠ High Risk",
            "Medium",
            "Forecast engine detected elevated risk."
        )

    # ==================================================
    # HIDDEN OPPORTUNITY
    # ==================================================

    if score < 40 and momentum > 1.5 and acceleration > 1.2:

        add(
            "💎 Hidden Opportunity",
            "Medium",
            "Momentum improving before score."
        )

# =====================================================
# SAVE
# =====================================================

alerts_df = pd.DataFrame(alerts)

severity_order = {
    "Critical":0,
    "High":1,
    "Medium":2
}

alerts_df["order"] = alerts_df["Severity"].map(severity_order)

alerts_df = alerts_df.sort_values(
    ["order","Confidence"],
    ascending=[True,False]
)

alerts_df.drop(columns="order", inplace=True)

alerts_df.to_csv(
    DATA / "alerts.csv",
    index=False
)

print("\nALERT ENGINE")
print("="*40)
print(f"Generated {len(alerts_df)} alerts")
print("Saved: data/alerts.csv")