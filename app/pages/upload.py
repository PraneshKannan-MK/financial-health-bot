import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from core.data_loader import load_financial_data

st.header("📤 Upload Financial Data")

uploaded_file = st.file_uploader(
    "Upload CSV or Excel file",
    type=["csv", "xls", "xlsx"]
)

if uploaded_file:
    try:
        df = load_financial_data(uploaded_file)
        st.session_state["data"] = df
        st.success("File uploaded successfully")
        st.dataframe(df.head())
    except Exception as e:
        st.error(str(e))