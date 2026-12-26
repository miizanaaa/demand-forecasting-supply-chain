# Retail Demand Forecasting & Supply Chain Analytics — Report

## 1. Executive Summary
Built an end-to-end demand forecasting pipeline for a simulated
HOFER-style retail chain (10 stores, 24 products, 3 years daily data).
Random Forest outperformed XGBoost with a Test MAE of 4.81 units.
Analysis revealed actionable insights for payment operations and inventory.

## 2. Dataset
- 263,040 sales rows, 657,849 payment rows, 263,040 inventory rows
- Synthetic and anonymized (GDPR-compliant)
- Factors: seasonality, temperature, Austrian holidays, promotions,
  weekday patterns, payment methods, shelf life, lead time

## 3. Modeling
- Time-based split: train <= 2024-06-30, val <= 2024-09-30, test > 2024-09-30
- Models: Random Forest Regressor vs XGBoost Regressor
- Random Forest best: Test MAE = 4.81

## 4. Key Findings
- Top features: lag_7, promotion, rolling_mean_30, holiday, rolling_mean_7
- Payment share: Card 51.75%, Cash 30.89%, Mobile 17.36%
- Failed transactions: ~2% on normal days, ~5% on Friday/Saturday
- Stockout: Bakery 1.7%, Produce 1.3%
- Waste: Bakery ~260k units, Dairy ~111k units

## 5. Recommendations
1. Increase POS terminals on Friday/Saturday to reduce failed payments
2. Promote mobile payments during promotions
3. Increase Beverage and Frozen stock on hot days (>25 C)
4. Focus waste reduction on Bakery and Dairy

## 6. Limitations
- Data is simulated; real-world data has more noise and external factors
- Only 3 years of data; more years would improve seasonality learning
- Weather is synthetic; real weather APIs should be used in production