# RAD Finance — Financial Data Dashboard with Python

Educational financial-data dashboard built with Python and Streamlit.

The project demonstrates an end-to-end analytical workflow: acquiring market data, cleaning it, calculating indicators and presenting interactive visualizations in the browser.

## Learning objectives

- consume external financial data;
- transform time-series data with Pandas;
- calculate returns, moving averages and volatility;
- create interactive financial charts;
- design resilient analytical applications with fallback data;
- connect data engineering concepts to a user-facing dashboard.

## Technology stack

| Area | Technologies |
| --- | --- |
| Application | Streamlit |
| Market data | yfinance |
| Data processing | Pandas, NumPy |
| Visualization | Plotly |
| Language | Python |

## Analytical pipeline

```text
Yahoo Finance
     │
     ▼
Data acquisition
     │
     ▼
Cleaning / normalization
     │
     ├── returns
     ├── moving averages
     ├── volatility
     └── trend classification
     │
     ▼
Streamlit dashboard
```

If the external data source is unavailable or incomplete, the application can fall back to a demonstrative dataset so the analytical workflow remains usable in class.

## Running locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Example assets

The interface supports examples such as Brazilian equities, international equities, the Bovespa index and Bitcoin, depending on data availability from the external provider.

## Academic scope

This project is designed for **teaching data analysis and dashboard construction**. It is not investment advice and is not intended to support automated trading or financial recommendations.

---

**Portfolio classification:** academic project · Python · Streamlit · financial data · data visualization
