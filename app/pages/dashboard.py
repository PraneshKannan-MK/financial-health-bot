import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from core.metrics import calculate_metrics

st.header("📈 Financial Dashboard")

if "data" not in st.session_state:
    st.warning("Please upload financial data first.")
else:
    metrics = calculate_metrics(st.session_state["data"])

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Revenue", f"₹{metrics['total_revenue']:,}")
    col2.metric("Total Expense", f"₹{metrics['total_expense']:,}")
    col3.metric("Net Profit", f"₹{metrics['net_profit']:,}")

    st.metric("Debt to Income Ratio", metrics["debt_to_income_ratio"])