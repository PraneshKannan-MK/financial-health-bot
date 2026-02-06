# Financial Health Assessment Tool for SMEs

This project is a web-based platform that helps small and medium enterprises (SMEs)
analyze their financial health using uploaded financial data.

## Features
- Upload CSV / Excel financial statements
- Revenue, expense, and profit analysis
- Financial risk assessment
- Actionable business recommendations
- Simple, non-technical explanations

## Tech Stack
- Python
- Streamlit
- Pandas
- Docker

## Run Locally
```bash
docker build -t financial-health-bot .
docker run -p 8501:8501 financial-health-bot