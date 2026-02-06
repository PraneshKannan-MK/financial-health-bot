import pandas as pd

REQUIRED_COLUMNS = {
    "month",
    "revenue",
    "expense",
    "loan_emi",
    "cash_balance"
}

def load_financial_data(file) -> pd.DataFrame:
    if file.name.endswith(".csv"):
        df = pd.read_csv(file)
    elif file.name.endswith((".xls", ".xlsx")):
        df = pd.read_excel(file)
    else:
        raise ValueError("Unsupported file format")

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    return df