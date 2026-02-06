## 📊 Financial Health Assessment Tool for SMEs

The Financial Health Assessment Tool is an AI-powered platform designed to help **small and medium enterprises (SMEs)** analyze their financial performance, identify risks, and receive **actionable business insights** in a simple and understandable manner.

The system processes structured financial data such as **CSV/XLSX files** and evaluates key financial dimensions including revenue, expenses, cash flow, liabilities, and operational efficiency. It combines **financial metrics, rule-based analysis, and LLM-driven insights** to translate raw financial data into clear recommendations for business owners and decision-makers.

### Key Features
- **Financial Health Evaluation**  
  Assesses profitability, liquidity, solvency, and efficiency using standard financial ratios and domain-specific heuristics.

- **Risk Assessment**  
  Identifies financial risk indicators such as cash flow stress, high leverage, expense overruns, and declining margins.

- **Actionable Recommendations**  
  Provides practical suggestions for cost optimization, working capital improvement, and financial stability.

- **Interactive Dashboard**  
  Streamlit-based interface with visual summaries, risk indicators, and key financial metrics for non-finance users.

- **AI-Generated Insights**  
  Uses a Large Language Model (LLM) to generate plain-language financial summaries and recommendations.

- **Extensible Design**  
  Architecture supports future integration with banking APIs, GST data, industry benchmarking, and multilingual outputs.

### Supported Inputs
- CSV / XLSX financial data uploads  
- Sample SME financial dataset included for testing and demonstration

### Technology Stack
- **Backend & Analysis**: Python, pandas  
- **Frontend**: Streamlit  
- **LLM Layer**: LLaMA-based client (extensible to GPT / Claude)  
- **Deployment**: Docker  

---

## 🌐 Application Access (Port Details)

The application runs on **port 8602**.

When running locally or inside Docker, the app can be accessed via:

- **Local URL**: http://localhost:8602  
- **Network URL**: http://172.17.0.4:8602  
- **External URL**: http://103.158.43.36:8602  

> Note: The external URL depends on the host machine and network configuration.

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/PraneshKannan-MK/financial-health-bot.git
cd financial-health-bot
