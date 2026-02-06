import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from core.metrics import calculate_metrics
from core.risk_engine import assess_financial_risk
from core.insights import build_summary
from llm.llama_client import call_llama

st.header("💡 AI-Powered Recommendations")

if "data" not in st.session_state:
    st.warning("Please upload financial data first.")
else:
    metrics = calculate_metrics(st.session_state["data"])
    risk = assess_financial_risk(metrics)
    summary = build_summary(metrics, risk)

    if st.button("Generate AI Insights"):
        with st.spinner("Calling local LLaMA 3.2..."):
            response = call_llama(summary)
            st.write(response)