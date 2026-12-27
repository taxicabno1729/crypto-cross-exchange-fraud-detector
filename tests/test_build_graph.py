"""Tests for src.build_graph."""

import pandas as pd

from src.build_graph import build_graph, detect_smurfing, detect_wash_trading


def make_tx_df(pairs, timestamps=None):
    df = pd.DataFrame(pairs, columns=["from_address", "to_address"])
    if timestamps is not None:
        df["timestamp"] = timestamps
    else:
        df["timestamp"] = pd.date_range("2024-01-01", periods=len(df), freq="5min")
    return df


def test_build_graph_node_and_edge_counts():
    df = make_tx_df([("0xAAA", "0xBBB"), ("0xBBB", "0xCCC"), ("0xAAA", "0xCCC")])
    G = build_graph(df)
    assert G.number_of_nodes() == 3
    assert G.number_of_edges() == 3


def test_detect_smurfing_flags_high_volume_senders():
    rows = [("0xAAA", f"0x{i:040d}") for i in range(12)]
    rows += [("0xBBB", "0xCCC")]
    df = make_tx_df(rows)
    flagged = detect_smurfing(df, threshold=10)
    assert flagged == ["0xAAA"]


def test_detect_smurfing_threshold_respected():
    rows = [("0xAAA", f"0x{i:040d}") for i in range(9)]
    df = make_tx_df(rows)
    assert detect_smurfing(df, threshold=10) == []


def test_detect_wash_trading_flags_frequent_senders():
    rows = [("0xAAA", f"0x{i:040d}") for i in range(6)]
    rows += [("0xBBB", "0xCCC")]
    df = make_tx_df(rows)
    flagged = detect_wash_trading(df)
    assert flagged == ["0xAAA"]


def test_committed_sample_fixture_builds_graph():
    df = pd.read_csv("data/sample_data.csv")
    G = build_graph(df)
    # 12 transactions across 13 distinct dummy addresses, all edges unique.
    assert G.number_of_edges() == 12
    assert G.number_of_nodes() == 13
