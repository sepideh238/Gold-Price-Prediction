# 📈 Gold Price Prediction using Machine Learning

This project focuses on predicting gold price returns using a **Linear Regression** model. It covers the end-to-end pipeline from data collection to evaluation.

## 🚀 Overview
The goal of this project is to analyze historical gold prices (2021-2025) and attempt to predict future returns based on historical lags. 

## 📂 Project Structure
- **data/**: Contains the historical gold price dataset (`gold_prices.csv`).
- **scripts/**: Python scripts for data fetching, analysis, and model training.
- **visuals/**: Generated plots showing price trends and prediction results.

## 📊 Key Results
The model's performance was evaluated using RMSE and R²:
- **RMSE:** 0.0130
- **R²:** -0.0250

> **Note:** The negative R² value suggests that the gold market during this period follows a "Random Walk," supporting the **Efficient Market Hypothesis (EMH)**.

## 🖼️ Visualizations

### 1. Gold Price Trend (2021-2025)
![Gold Price Trend](visuals/gold_trend_plot.png)

### 2. Actual vs Predicted Returns
![Actual vs Predicted](visuals/prediction_vs_actual.png)

## 🛠️ Requirements
- `yfinance`
- `pandas`
- `matplotlib`
- `scikit-learn`

---
*Developed as part of a Data Science Portfolio.*
