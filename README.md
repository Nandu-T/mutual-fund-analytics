# Mutual Fund Analytics

End-to-end analysis of 40 Indian mutual funds using Python, pandas and Streamlit.

## What it does
- Validates and cleans fund master data and 46,000 NAV records
- Calculates CAGR, annualised volatility and Sharpe ratio for each fund
- Interactive dashboard with category filters and a risk vs return chart

## Key insight
The best risk-adjusted fund (Large Cap, Sharpe 1.72, 14% volatility) beats the highest-return fund (Mid Cap, 32.8% CAGR, Sharpe 1.36) on a risk-adjusted basis.

## Project structure
- validate_codes.py: data validation checks
- clean_data.py: cleaning and standardisation
- analysis.py: metrics calculation
- dashboard/app.py: Streamlit dashboard

## How to run
pip install -r requirements.txt
python clean_data.py
python analysis.py
streamlit run dashboard/app.py

## Tech stack
Python, pandas, NumPy, Plotly, Streamlit