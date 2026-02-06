def assess_financial_risk(metrics: dict) -> dict:
    score = 0

    if metrics["net_profit"] < 0:
        score += 3

    if metrics["debt_to_income_ratio"] > 0.4:
        score += 3

    if metrics["avg_cash_balance"] < 200000:
        score += 2

    if score <= 2:
        level = "Low"
    elif score <= 5:
        level = "Medium"
    else:
        level = "High"

    return {
        "risk_score": score,
        "risk_level": level
    }