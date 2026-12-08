#!/usr/bin/env python3
"""
Validate risk scores for cross-exchange fraud detector.
Checks score range 0-100, no nulls, unique wallet addresses.
"""

import argparse
import pandas as pd


def validate_scores(scores_df: pd.DataFrame) -> dict:
    """
    Validate risk score data quality.
    Returns dict with 'total', 'passed', 'failed', 'notes'.
    """
    results = {"total": len(scores_df), "passed": 0, "failed": [], "notes": []}

    # Score range 0-100
    out_of_range = ((scores_df["risk_score"] < 0) | (scores_df["risk_score"] > 100)).sum()
    if out_of_range > 0:
        results["failed"].append(f"{out_of_range} rows have risk_score outside [0,100]")
    else:
        results["passed"] += 1

    # No null wallet addresses
    null_wallets = scores_df["wallet_address"].isna().sum()
    if null_wallets > 0:
        results["failed"].append(f"{null_wallets} rows have null wallet_address")
    else:
        results["passed"] += 1

    # Unique wallet addresses
    if scores_df["wallet_address"].nunique() != len(scores_df):
        results["failed"].append("Duplicate wallet_address values found")
    else:
        results["passed"] += 1

    return results


def main():
    parser = argparse.ArgumentParser(description="Validate risk scores")
    parser.add_argument("--scores", required=True, help="Path to risk scores CSV")
    args = parser.parse_args()

    scores_df = pd.read_csv(args.scores)
    results = validate_scores(scores_df)

    print(f"Total wallets: {results['total']}")
    print(f"Passed checks: {results['passed']}")
    if results["failed"]:
        print("Failed checks:")
        for f in results["failed"]:
            print(f"  - {f}")
    else:
        print("All checks passed!")


if __name__ == "__main__":
    main()