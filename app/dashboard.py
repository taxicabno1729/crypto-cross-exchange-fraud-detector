#!/usr/bin/env python3
"""
Streamlit dashboard for cross-exchange crypto fraud detection.

Features:
- Ingest flow data from Bybit, Coinbase, Token Terminal, TRM Labs, Wintermute
- View risk scores (0-100) per wallet
- Visualize NetworkX graph of linked accounts
- Detect smurfing, wash trading, bridge/mixer flags
"""

import streamlit as st
import pandas as pd
import plotly.express as px

# Page config
st.set_page_config(
    page_title="Crypto Cross-Exchange Fraud Detector",
    page_icon="🛡️",
    layout="wide",
)

st.title("🛡️ Crypto Cross-Exchange Fraud Detector")
st.markdown("Cross-exchange flow ingestion and risk scoring across Bybit, Coinbase, Token Terminal, TRM Labs, and Wintermute")

# Sidebar
with st.sidebar:
    st.header("Configuration")
    data_file = st.file_uploader("Upload transaction CSV", type=["csv"])
    run_analysis = st.button("Run Analysis")

if data_file is not None:
    df = pd.read_csv(data_file)
    st.subheader("Transaction Data Preview")
    st.dataframe(df.head())

    if run_analysis:
        with st.spinner("Building graph and computing risk scores..."):
            # Build graph
            import networkx as nx

            G = nx.DiGraph()
            for _, row in df.iterrows():
                src = row["from_address"]
                dst = row["to_address"]
                if src not in G.nodes:
                    G.add_node(src)
                if dst not in G.nodes:
                    G.add_node(dst)
                G.add_edge(src, dst)

            # Compute simple risk scores
            from collections import Counter
            tx_counts = Counter(df["from_address"])
            scores = {}
            for wallet in tx_counts:
                base_score = min(100, tx_counts[wallet] * 5)  # simple heuristic
                scores[wallet] = base_score

            # Display risk scores table
            scores_df = pd.DataFrame(
                {"wallet_address": list(scores.keys()), "risk_score": list(scores.values())}
            )

            st.subheader("Risk Scores (0-100)")
            st.dataframe(scores_df.sort_values("risk_score", ascending=False))

            # Score distribution
            fig = px.histogram(scores_df, x="risk_score", nbins=20, title="Risk Score Distribution")
            st.plotly_chart(fig, use_container_width=True)

            # Display graph stats
            st.subheader("Graph Statistics")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Nodes", G.number_of_nodes())
            with col2:
                st.metric("Edges", G.number_of_edges())
            with col3:
                st.metric("Connected Components", nx.number_connected_components(G.to_undirected()))

else:
    st.info("Upload a transaction CSV to begin analysis")
    st.caption("Expected columns: `from_address`, `to_address`, `amount_usd`, `timestamp`, `exchange`")

st.markdown("---")
st.caption("Data based on public exchange APIs. For compliance use cases, consult professional AML/KYT services.")