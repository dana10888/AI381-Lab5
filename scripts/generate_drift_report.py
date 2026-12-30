import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset

# Reference dataset
reference = pd.read_csv("churn_v1.csv")

# Current dataset
current = pd.read_csv("churn_v2.csv")
current = current.rename(columns={"monthly_fee": "monthly_charges"})

features = [
    "tenure_months",
    "monthly_charges",
    "contract",
    "internet_service",
    "support_calls",
]

reference = reference[features].copy()
current = current[features].copy()

# Simulate deliberate data drift
current["monthly_charges"] *= 1.25
current["tenure_months"] = (current["tenure_months"] - 12).clip(lower=0)
current["support_calls"] = (current["support_calls"] + 2).clip(upper=10)
current["contract"] = "month-to-month"

# Generate report
report = Report([DataDriftPreset()])

result = report.run(
    reference_data=reference,
    current_data=current
)

result.save_html("reports/drift_report.html")

print("Drift report generated successfully!")
print("Reference rows:", len(reference))
print("Shifted rows:", len(current))
print("Report: reports/drift_report.html")
