import json
from pathlib import Path

import pandas as pd

OUTPUT_FILE = Path("/app/microfinance_analysis.json")

BORROWERS = pd.read_csv("/app/borrowers.csv")
LOANS = pd.read_csv("/app/loans.csv")
REPAYMENTS = pd.read_csv("/app/repayments.csv")
BRANCHES = pd.read_csv("/app/branches.csv")


def load_output():
    assert OUTPUT_FILE.exists(), (
        "microfinance_analysis.json was not generated."
    )

    with OUTPUT_FILE.open("r") as f:
        return json.load(f)


def repayment_summary():
    return (
        REPAYMENTS.groupby("loan_id")["amount_paid"]
        .sum()
        .reset_index()
    )


def loan_analysis():
    summary = repayment_summary()

    merged = LOANS.merge(
        summary,
        on="loan_id",
        how="left"
    )

    merged["amount_paid"] = (
        merged["amount_paid"]
        .fillna(0)
    )

    merged["repayment_percent"] = (
        merged["amount_paid"]
        / merged["loan_amount"]
    ) * 100

    return merged


# -------------------------------------------------------
# Output Structure
# -------------------------------------------------------

def test_required_sections_exist():

    output = load_output()

    expected = {
        "portfolio_summary",
        "branch_statistics",
        "high_risk_loans",
        "data_quality_issues",
        "anomaly_report",
    }

    assert expected.issubset(output.keys())


# -------------------------------------------------------
# Portfolio Summary
# -------------------------------------------------------

def test_portfolio_summary():

    output = load_output()

    portfolio = output["portfolio_summary"]

    assert portfolio["total_borrowers"] == BORROWERS["borrower_id"].nunique()

    assert portfolio["total_loans"] == LOANS["loan_id"].nunique()

    assert portfolio["active_loans"] == (
        LOANS["status"]
        .str.lower()
        .eq("active")
        .sum()
    )

    assert portfolio["closed_loans"] == (
        LOANS["status"]
        .str.lower()
        .eq("closed")
        .sum()
    )

    assert portfolio["total_disbursed"] == float(
        LOANS["loan_amount"].sum()
    )

    assert portfolio["total_collected"] == float(
        REPAYMENTS["amount_paid"].sum()
    )


# -------------------------------------------------------
# Branch Statistics
# -------------------------------------------------------

def test_branch_statistics():

    output = load_output()

    stats = output["branch_statistics"]

    assert len(stats) == len(BRANCHES)

    ids = {
        item["branch_id"]
        for item in stats
    }

    assert ids == set(BRANCHES["branch_id"])


# -------------------------------------------------------
# High Risk Loans
# -------------------------------------------------------

def test_high_risk_loans():

    output = load_output()

    expected = set(
        loan_analysis()
        .loc[
            lambda df: df["repayment_percent"] < 80,
            "loan_id"
        ]
    )

    actual = {
        row["loan_id"]
        for row in output["high_risk_loans"]
    }

    assert actual == expected


# -------------------------------------------------------
# Duplicate Borrowers
# -------------------------------------------------------

def test_duplicate_borrowers():

    output = load_output()

    expected = set(
        BORROWERS[
            BORROWERS.duplicated(
                "borrower_id",
                keep=False
            )
        ]["borrower_id"]
    )

    actual = {
        item["borrower_id"]
        for item in output["data_quality_issues"]
        if item["issue"] == "Duplicate borrower"
    }

    assert actual == expected


# -------------------------------------------------------
# Missing Borrowers
# -------------------------------------------------------

def test_missing_borrowers():

    output = load_output()

    expected = set(
        LOANS[
            ~LOANS["borrower_id"].isin(
                BORROWERS["borrower_id"]
            )
        ]["loan_id"]
    )

    actual = {
        item["loan_id"]
        for item in output["anomaly_report"]
        if item["type"] == "Missing borrower"
    }

    assert actual == expected


# -------------------------------------------------------
# Missing Loans
# -------------------------------------------------------

def test_missing_repayments():

    output = load_output()

    expected = set(
        REPAYMENTS[
            ~REPAYMENTS["loan_id"].isin(
                LOANS["loan_id"]
            )
        ]["repayment_id"]
    )

    actual = {
        item["repayment_id"]
        for item in output["anomaly_report"]
        if item["type"] == "Repayment without loan"
    }

    assert actual == expected


# -------------------------------------------------------
# Overpayments
# -------------------------------------------------------

def test_overpayments():

    output = load_output()

    merged = loan_analysis()

    expected = set(
        merged[
            merged["amount_paid"]
            > merged["loan_amount"]
        ]["loan_id"]
    )

    actual = {
        item["loan_id"]
        for item in output["anomaly_report"]
        if item["type"] == "Overpayment"
    }

    assert actual == expected
