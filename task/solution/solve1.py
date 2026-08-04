import json
import pandas as pd

# --------------------------------------------------
# Read Input Files
# --------------------------------------------------

borrowers = pd.read_csv("/app/borrowers.csv")
loans = pd.read_csv("/app/loans.csv")
repayments = pd.read_csv("/app/repayments.csv")
branches = pd.read_csv("/app/branches.csv")

# --------------------------------------------------
# Portfolio Summary
# --------------------------------------------------

portfolio = {}

portfolio["total_borrowers"] = borrowers["borrower_id"].nunique()
portfolio["total_loans"] = loans["loan_id"].nunique()

portfolio["active_loans"] = (
    loans["status"]
    .str.lower()
    .eq("active")
    .sum()
)

portfolio["closed_loans"] = (
    loans["status"]
    .str.lower()
    .eq("closed")
    .sum()
)

portfolio["total_disbursed"] = float(
    loans["loan_amount"].sum()
)

# --------------------------------------------------
# Repayment Analysis
# --------------------------------------------------

repayment_summary = (
    repayments
    .groupby("loan_id")
    .agg(
        amount_due=("amount_due", "sum"),
        amount_paid=("amount_paid", "sum")
    )
    .reset_index()
)

loan_analysis = loans.merge(
    repayment_summary,
    on="loan_id",
    how="left"
)

loan_analysis["amount_due"] = loan_analysis["amount_due"].fillna(0)
loan_analysis["amount_paid"] = loan_analysis["amount_paid"].fillna(0)

loan_analysis["repayment_percent"] = (
    loan_analysis["amount_paid"]
    / loan_analysis["amount_due"].replace(0, 1)
) * 100

portfolio["total_collected"] = float(
    loan_analysis["amount_paid"].sum()
)

# --------------------------------------------------
# High Risk Loans
# --------------------------------------------------

high_risk = loan_analysis[
    loan_analysis["repayment_percent"] < 80
]

high_risk_loans = high_risk[
    [
        "loan_id",
        "borrower_id",
        "loan_amount",
        "amount_due",
        "amount_paid",
        "repayment_percent"
    ]
].to_dict(orient="records")

# --------------------------------------------------
# Branch Statistics
# --------------------------------------------------

loan_stats = (
    loans
    .groupby("branch_id")
    .agg(
        total_loans=("loan_id", "count"),
        total_disbursed=("loan_amount", "sum")
    )
    .reset_index()
)

borrower_stats = (
    borrowers
    .groupby("branch_id")
    .agg(
        total_borrowers=("borrower_id", "nunique")
    )
    .reset_index()
)

branch_stats = (
    branches
    .merge(borrower_stats, on="branch_id", how="left")
    .merge(loan_stats, on="branch_id", how="left")
)

branch_stats["total_borrowers"] = (
    branch_stats["total_borrowers"].fillna(0).astype(int)
)

branch_stats["total_loans"] = (
    branch_stats["total_loans"].fillna(0).astype(int)
)

branch_stats["total_disbursed"] = (
    branch_stats["total_disbursed"].fillna(0)
)

branch_statistics = branch_stats.to_dict(
    orient="records"
)

# --------------------------------------------------
# Data Quality Issues
# --------------------------------------------------

issues = []

duplicate_borrowers = borrowers[
    borrowers.duplicated(
        "borrower_id",
        keep=False
    )
]

for _, row in duplicate_borrowers.iterrows():
    issues.append({
        "issue": "Duplicate borrower",
        "borrower_id": row["borrower_id"]
    })

closed_balance = loan_analysis[
    (loan_analysis["status"].str.lower() == "closed")
    &
    (
        loan_analysis["amount_paid"]
        < loan_analysis["amount_due"]
    )
]

for _, row in closed_balance.iterrows():
    issues.append({
        "issue": "Closed loan with outstanding balance",
        "loan_id": row["loan_id"]
    })

# --------------------------------------------------
# Anomaly Report
# --------------------------------------------------

anomalies = []

missing_borrowers = loans[
    ~loans["borrower_id"].isin(
        borrowers["borrower_id"]
    )
]

for _, row in missing_borrowers.iterrows():
    anomalies.append({
        "type": "Missing borrower",
        "loan_id": row["loan_id"]
    })

missing_loans = repayments[
    ~repayments["loan_id"].isin(
        loans["loan_id"]
    )
]

for _, row in missing_loans.iterrows():
    anomalies.append({
        "type": "Repayment without loan",
        "repayment_id": row["repayment_id"]
    })

overpaid = loan_analysis[
    loan_analysis["amount_paid"]
    > loan_analysis["amount_due"]
]

for _, row in overpaid.iterrows():
    anomalies.append({
        "type": "Overpayment",
        "loan_id": row["loan_id"]
    })

# --------------------------------------------------
# Final Output
# --------------------------------------------------

output = {
    "portfolio_summary": portfolio,
    "branch_statistics": branch_statistics,
    "high_risk_loans": high_risk_loans,
    "data_quality_issues": issues,
    "anomaly_report": anomalies
}

with open("/app/microfinance_analysis.json", "w") as f:
    json.dump(output, f, indent=4)
