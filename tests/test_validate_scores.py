"""Tests for src.validate_scores."""

import pandas as pd

from src.validate_scores import validate_scores


def make_scores_df(wallets, scores):
    return pd.DataFrame({"wallet_address": wallets, "risk_score": scores})


def test_valid_scores_pass_all_checks():
    df = make_scores_df(
        ["0xAAA", "0xBBB", "0xCCC"],
        [0, 55, 100],
    )
    results = validate_scores(df)
    assert results["total"] == 3
    assert results["passed"] == 3
    assert results["failed"] == []


def test_out_of_range_score_fails():
    df = make_scores_df(["0xAAA", "0xBBB"], [50, 150])
    results = validate_scores(df)
    assert any("outside [0,100]" in f for f in results["failed"])


def test_null_wallet_address_fails():
    df = make_scores_df(["0xAAA", None], [10, 20])
    results = validate_scores(df)
    assert any("null wallet_address" in f for f in results["failed"])


def test_duplicate_wallet_address_fails():
    df = make_scores_df(["0xAAA", "0xAAA"], [10, 20])
    results = validate_scores(df)
    assert any("Duplicate" in f for f in results["failed"])


def test_committed_sample_scores_fixture_is_valid():
    """The committed fixture must itself pass validation (used by CI and docs)."""
    df = pd.read_csv("data/sample_scores.csv")
    results = validate_scores(df)
    assert results["failed"] == []
    assert results["passed"] == 3
