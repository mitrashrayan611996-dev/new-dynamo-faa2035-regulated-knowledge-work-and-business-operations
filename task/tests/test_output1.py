#!/usr/bin/env python
# coding: utf-8

# In[2]:


import json
import os

import pandas as pd


OUTPUT_FILE = "/app/microfinance_analysis.json"


# In[ ]:


borrowers = pd.read_csv("/app/borrowers.csv")
loans = pd.read_csv("/app/loans.csv")
repayments = pd.read_csv("/app/repayments.csv")
branches = pd.read_csv("/app/branches.csv")

# ----------------------------
# Portfolio Summary
# ----------------------------

portfolio = {}

portfolio["total_borrowers"] = borrowers["borrower_id"].nunique()
portfolio["total_loans"] = len(loans)

portfolio["active_loans"] = (
    loans["loan_status"]
    .str.lower()
    .eq("active")
    .sum()
)

portfolio["closed_loans"] = (
    loans["loan_status"]
    .str.lower()
    .eq("closed")
    .sum()
)

portfolio["total_disbursed"] = float(loans["loan_amount"].sum())

# ----------------------------
# Repayment Analysis
# ----------------------------

repayment_summary = (
    repayments
    .groupby("loan_id")["amount_paid"]
    .sum()
    .reset_index()
)

loan_analysis = loans.merge(
    repayment_summary,
    on="loan_id",
    how="left"
)

loan_analysis["amount_paid"] = (
    loan_analysis["amount_paid"]
    .fillna(0)
)

loan_analysis["repayment_percent"] = (
    loan_analysis["amount_paid"]
    / loan_analysis["loan_amount"]
) * 100

portfolio["total_collected"] = float(
    loan_analysis["amount_paid"].sum()
)

# ----------------------------
# High Risk Loans
# ----------------------------

high_risk = loan_analysis[
    loan_analysis["repayment_percent"] < 80
]

high_risk_loans = (
    high_risk[
        [
            "loan_id",
            "borrower_id",
            "loan_amount",
            "amount_paid",
            "repayment_percent",
        ]
    ]
    .to_dict(orient="records")
)

# ----------------------------
# Branch Statistics
# ----------------------------

branch_stats = (
    borrowers
    .merge(loans, on="borrower_id")
    .groupby("branch_id")
    .agg(
        borrowers=("borrower_id", "nunique"),
        loans=("loan_id", "count"),
        disbursed=("loan_amount", "sum"),
    )
    .reset_index()
)

branch_stats = (
    branch_stats
    .merge(branches, on="branch_id")
)

branch_statistics = branch_stats.to_dict(
    orient="records"
)

# ----------------------------
# Data Quality Issues
# ----------------------------

issues = []

duplicates = borrowers[
    borrowers.duplicated(
        "borrower_id",
        keep=False,
    )
]

for _, row in duplicates.iterrows():
    issues.append({
        "issue": "Duplicate borrower",
        "borrower_id": row["borrower_id"],
    })

closed_balance = loan_analysis[
    (loan_analysis.loan_status.str.lower() == "closed")
    &
    (
        loan_analysis.amount_paid
        < loan_analysis.loan_amount
    )
]

for _, row in closed_balance.iterrows():
    issues.append({
        "issue": "Closed loan with outstanding balance",
        "loan_id": row["loan_id"],
    })

# ----------------------------
# Anomalies
# ----------------------------

anomalies = []

missing_borrowers = loans[
    ~loans.borrower_id.isin(
        borrowers.borrower_id
    )
]

for _, row in missing_borrowers.iterrows():
    anomalies.append({
        "type": "Missing borrower",
        "loan_id": row["loan_id"],
    })

missing_loans = repayments[
    ~repayments.loan_id.isin(
        loans.loan_id
    )
]

for _, row in missing_loans.iterrows():
    anomalies.append({
        "type": "Repayment without loan",
        "repayment_id": row["repayment_id"],
    })

overpaid = loan_analysis[
    loan_analysis.amount_paid
    > loan_analysis.loan_amount
]

for _, row in overpaid.iterrows():
    anomalies.append({
        "type": "Overpayment",
        "loan_id": row["loan_id"],
    })

# ----------------------------
# Final JSON
# ----------------------------

output = {
    "portfolio_summary": portfolio,
    "branch_statistics": branch_statistics,
    "high_risk_loans": high_risk_loans,
    "data_quality_issues": issues,
    "anomaly_report": anomalies,
}

with open(
    "/app/microfinance_analysis.json",
    "w",
) as f:
    json.dump(
        output,
        f,
        indent=4,
    )


# In[ ]:





# In[ ]:





# In[ ]:




