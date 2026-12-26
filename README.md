# Retail Demand Forecasting & Supply Chain Analytics

End-to-end data science project simulating a HOFER-style retail chain:
demand forecasting, payment analysis, and inventory optimization.

## Dataset (synthetic, GDPR-compliant)
- 10 stores (Austria) x 24 products (5 categories) x 3 years daily
- 263,040 sales rows, 657,849 payment rows, 263,040 inventory rows

## Methodology
1. Data simulation (src/generate_data.py, src/generate_inventory.py)
2. EDA (notebooks/01_eda.ipynb)
3. Feature engineering: lag/rolling features, calendar, weather, promo
4. Modeling: Random Forest vs XGBoost, time-based split
5. Business analytics: payment share, stockout, waste
6. Streamlit dashboard (src/app.py)

## Key Results
- Test MAE: 4.81 (Random Forest)
- Top features: lag_7, promotion, rolling_mean_30, holiday, rolling_mean_7
- Payment share: Card 51.75%, Cash 30.89%, Mobile 17.36%
- Failed transactions: ~2% normal days vs ~5% Friday/Saturday
- Stockout: Bakery 1.7%, Produce 1.3%
- Waste: Bakery ~260k units, Dairy ~111k units

## Insights
- Increase POS terminals on Friday/Saturday
- Promote mobile payments during promotions
- Increase Beverage/Frozen stock on hot days (>25 C)
- Focus waste reduction on Bakery and Dairy

## Run

```bash
pip install -r requirements.txt
python src/generate_data.py
python src/generate_inventory.py
streamlit run src/app.py
```
## Author
Mohammadreza Mirzaesmaeili
GitHub: github.com/miizanaaa