def build_summary(metrics: dict, risk: dict) -> str:
    return f"""
You are a financial advisor for Indian SMEs.

Financial Summary:
- Total Revenue: ₹{metrics['total_revenue']}
- Total Expense: ₹{metrics['total_expense']}
- Net Profit: ₹{metrics['net_profit']}
- Debt to Income Ratio: {metrics['debt_to_income_ratio']}
- Average Cash Balance: ₹{metrics['avg_cash_balance']}

Overall Risk Level: {risk['risk_level']}

Provide clear, actionable financial recommendations in simple language.
"""