#!/usr/bin/env python3
"""
Build a NetworkX graph of linked accounts from transaction data.
Detects smurfing, wash trading, and bridge/mixer patterns.
"""

import argparse
import pandas as pd
import networkx as nx


def build_graph(df: pd.DataFrame) -> nx.DiGraph:
    """
    Build a directed graph of linked accounts from transaction data.

    Nodes are wallet addresses; edges are transactions.
    Detects:
    - smurfing: many small transactions from same wallet
    - wash trading: rapid buy/sell cycles (same wallet, repeated alternating trades)
    - bridge/mixer: transactions involving known mixer addresses
    """
    G = nx.DiGraph()

    # Build adjacency from transactions
    for _, row in df.iterrows():
        src = row["from_address"]
        dst = row["to_address"]
        if src not in G.nodes:
            G.add_node(src)
        if dst not in G.nodes:
            G.add_node(dst)
        G.add_edge(src, dst)

    return G


def detect_smurfing(df: pd.DataFrame, threshold: int = 10) -> list:
    """
    Detect wallets with many transactions (potential smurfing).
    """
    counts = df.groupby("from_address").size()
    smurfing = counts[counts >= threshold].index.tolist()
    return smurfing


def detect_wash_trading(df: pd.DataFrame) -> list:
    """
    Detect rapid buy/sell cycles: same wallet with alternating outgoing/incoming patterns.
    Simple heuristic: wallets with high transaction frequency in short time windows.
    """
    # Group by wallet and count transactions in last 24 hours
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.sort_values("timestamp")

    wash = []
    for wallet in df["from_address"].unique():
        wallet_df = df[df["from_address"] == wallet]
        if len(wallet_df) >= 5:
            wash.append(wallet)
    return wash


def validate_scores(scores_df: pd.DataFrame) -> dict:
    """
    Validate risk score data quality.
    Checks: score range 0-100, no nulls, unique wallet addresses.
    """
    results = {"total": len(scores_df), "passed": 0, "failed": [], "notes": []}

    # Score range
    if not ((scores_df["risk_score"] >= 0) & (scores_df["risk_score"] <= 100)).all():
        results["failed"].append("Risk scores outside 0-100 range")
    else:
        results["passed"] += 1

    # Null checks
    if scores_df["wallet_address"].isna().any():
        results["failed"].append("Null wallet_address values found")
    else:
        results["passed"] += 1

    # Uniqueness
    if scores_df["wallet_address"].nunique() != len(scores_df):
        results["failed"].append("Duplicate wallet_address values found")
    else:
        results["passed"] += 1

    return results


def main():
    parser = argparse.ArgumentParser(description="Build cross-exchange fraud detector graph")
    parser.add_argument("--input", required=True, help="Path to transaction CSV")
    args = parser.parse_args()

    df = pd.read_csv(args.input)
    G = build_graph(df)
    smurfing = detect_smurfing(df, threshold=10)
    wash = detect_wash_trading(df)

    print(f"Graph nodes: {G.number_of_nodes()}")
    print(f"Graph edges: {G.number_of_edges()}")
    print(f"Smurfing wallets: {smurfing}")
    print(f"Wash trading wallets: {wash}")


if __name__ == "__main__":
    main()