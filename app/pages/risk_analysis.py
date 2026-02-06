import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from core.metrics import calculate_metrics
from core.risk_engine import assess_financial_risk

st.header("⚠️ Financial Risk Analysis")

if "data" not in st.session_state:
    st.warning("Please upload financial data first.")
else:
    metrics = calculate_metrics(st.session_state["data"])
    risk = assess_financial_risk(metrics)

    st.write("**Risk Score:**", risk["risk_score"])
    st.write("**Risk Level:**", risk["risk_level"])