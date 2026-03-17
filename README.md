# Customer Churn Prediction

An end-to-end machine learning project predicting which telecom
customers are likely to cancel their subscription, enabling
proactive retention campaigns.

## Live dashboard
[View Tableau Dashboard](https://public.tableau.com/app/profile/shirisha.suruguru3037/viz/CustomerChurnPredictionDashboard_17737046092880/CustomerChurnDashboard)

## Project results
| Metric | Score |
|--------|-------|
| AUC-ROC | 0.8389 |
| Recall (churners) | 0.78 |
| Precision (churners) | 0.56 |
| High-risk customers identified | 308 |

## Key business findings
- Customers on month-to-month contracts with tenure under
  12 months are 3x more likely to churn
- Churned customers pay on average $13/month more than
  retained customers
- Top 3 churn drivers: tenure, contract type, monthly charges

## Project structure
```
customer-churn-prediction/
├── data/                          # CSVs and output files
├── notebooks/
│   ├── 01_EDA_and_data_loading.ipynb
│   ├── 02_ETL_and_cleaning.ipynb
│   ├── 03_model_training.ipynb
│   ├── 04_evaluation_and_SHAP.ipynb
│   └── 05_SHAP_analysis.ipynb
├── src/
│   ├── preprocess.py              # Cleaning and feature engineering
│   └── train.py                   # Model training pipeline
├── models/
│   └── model_card.md              # Model documentation
├── dashboard/
│   └── dashboard_data.xlsx        # Tableau data source
├── docs/
│   ├── confusion_matrix.png
│   ├── roc_curve.png
│   └── shap_beeswarm.png
├── requirements.txt
└── README.md
```

## How to run
```bash
# Clone the repo
git clone https://github.com/Shirisha-S1/customer-churn-prediction
cd customer-churn-prediction

# Install dependencies
pip3 install -r requirements.txt

# Download dataset from Kaggle
# kaggle.com/datasets/blastchar/telco-customer-churn
# Save to data/WA_Fn-UseC_-Telco-Customer-Churn.csv

# Run notebooks in order
jupyter notebook notebooks/
```

## Tech stack
| Tool | Purpose |
|------|---------|
| Python 3.12 | Core language |
| pandas | Data cleaning and ETL |
| scikit-learn | Preprocessing and evaluation |
| XGBoost | Churn prediction model |
| SHAP | Model explainability |
| Tableau Public | Interactive dashboard |
| Jupyter | Development environment |
| VS Code | Code editor |

## Business recommendation
Target the 308 high-risk customers with proactive retention
offers — prioritising those on month-to-month contracts
with tenure under 12 months and monthly charges above $65.
A 10% retention rate on these customers recovers significant
monthly recurring revenue.

## What I learned
- Handling class imbalance with scale_pos_weight in XGBoost
- Using SHAP values to translate model output into
  business recommendations
- Building an end-to-end ML pipeline from raw CSV to
  published dashboard
- Threshold tuning to match retention budget constraints