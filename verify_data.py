import pandas as pd

# Load Dataset A
telco = pd.read_csv('data/WA_Fn-UseC_-Telco-Customer-Churn.csv')
print("Telco shape:", telco.shape)           # Expected: (7043, 21)
print("Churn distribution:\n", telco['Churn'].value_counts())
print("Null counts:\n", telco.isnull().sum())

# Load Dataset B (Excel)
ecom = pd.read_excel('data/E Commerce Dataset.xlsx', sheet_name='E Comm')
print("\nE-Commerce shape:", ecom.shape)      # Expected: (5630, 20)
print("Churn column:", ecom['Churn'].value_counts())