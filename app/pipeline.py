import subprocess
import sys
from pathlib import Path

# =====================================================
# Project Root
# =====================================================

ROOT = Path(__file__).resolve().parent.parent

# =====================================================
# Analytics Pipeline
# =====================================================

SCRIPTS = [

    # ---------------------------------------------
    # Analytics
    # ---------------------------------------------

    "app/analyzers/topic_volume.py",
    "app/analyzers/narrative_heatmap.py",
    "app/analyzers/narrative_momentum.py",
    "app/analyzers/narrative_acceleration.py",
    "app/analyzers/narrative_drivers.py",
    "app/analyzers/narrative_ranking.py",

    # ---------------------------------------------
    # Intelligence
    # ---------------------------------------------

    "app/analyzers/narrative_intelligence.py",
    "app/analyzers/narrative_rotation.py",
    "app/analyzers/money_flow.py",
    "app/analyzers/narrative_signals.py",

    # ---------------------------------------------
    # Forecasting
    # ---------------------------------------------

    "app/analyzers/narrative_forecast_v2.py",

    # ---------------------------------------------
    # Analytics Engine
    # ---------------------------------------------

    "app/analytics/trend_engine.py",
    "app/analyzers/opportunity_matrix.py",
    "app/analyzers/correlation_engine.py",
    "app/analyzers/relationship_graph.py",
    "app/analytics/capital_flow.py",
    "app/analytics/opportunity_scanner.py",

    # ---------------------------------------------
    # Reporting
    # ---------------------------------------------

    "app/analyzers/alert_engine.py",
    "app/analyzers/executive_report.py",

    # ---------------------------------------------
    # History
    # ---------------------------------------------

    "app/analyzers/history_engine.py",

]

# =====================================================
# Run Pipeline
# =====================================================

print("=" * 70)
print("Running Polymarket Intelligence Pipeline")
print("=" * 70)

failed = False

for script in SCRIPTS:

    print(f"\n▶ Running {script}")

    module = (
        script
        .replace("/", ".")
        .replace("\\", ".")
        .replace(".py", "")
    )

    result = subprocess.run(

        [
            sys.executable,
            "-m",
            module
        ],

        cwd=ROOT

    )

    if result.returncode != 0:

        print(f"\n❌ FAILED : {script}")

        failed = True

        break

    print(f"✅ Finished : {script}")

# =====================================================
# Finish
# =====================================================

print("\n" + "=" * 70)

if failed:

    print("Pipeline stopped because of an error.")

else:

    print("✅ Pipeline completed successfully.")

print("=" * 70)

