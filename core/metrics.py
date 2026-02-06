def calculate_metrics(df):
    total_revenue = df["revenue"].sum()
    total_expense = df["expense"].sum()
    net_profit = total_revenue - total_expense

    debt_to_income = df["loan_emi"].sum() / max(total_revenue, 1)
    avg_cash = df["cash_balance"].mean()

    return {
        "total_revenue": round(total_revenue, 2),
        "total_expense": round(total_expense, 2),
        "net_profit": round(net_profit, 2),
        "debt_to_income_ratio": round(debt_to_income, 2),
        "avg_cash_balance": round(avg_cash, 2)
    }