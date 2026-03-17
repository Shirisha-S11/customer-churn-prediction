import pandas as pd
import numpy as np

print("=" * 50)
print("PHASE 1 — Dataset verification")
print("=" * 50)

# Load Dataset A — IBM Telco
telco = pd.read_csv('data/WA_Fn-UseC_-Telco-Customer-Churn.csv')

print("\n--- IBM Telco Dataset ---")
print(f"Shape:            {telco.shape}  (expected 7043 x 21)")
print(f"Churn distribution:\n{telco['Churn'].value_counts()}")
print(f"Churn rate:       {(telco['Churn'] == 'Yes').mean():.1%}")
print(f"Null values:      {telco.isnull().sum().sum()}")
print(f"TotalCharges type:{telco['TotalCharges'].dtype}  (expect object)")

# Check the known blank string issue
blank = telco[telco['TotalCharges'].str.strip() == '']
print(f"Blank TotalCharges: {len(blank)} rows  (expect 11)")

print("\n--- Load complete ---")
print("Download verified. Ready for Phase 2 ETL.")