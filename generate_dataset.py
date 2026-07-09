"""
generate_dataset.py
Creates a synthetic 'customer_data.csv' dataset for Exploratory Data Analysis.
Mimics a typical retail/e-commerce customer dataset with numeric,
categorical, and slightly skewed/anomalous data (for realistic EDA).
"""

import numpy as np
import pandas as pd

np.random.seed(42)

n = 300

genders = np.random.choice(["Male", "Female"], size=n, p=[0.48, 0.52])
regions = np.random.choice(
    ["North", "South", "East", "West"], size=n, p=[0.3, 0.25, 0.25, 0.2]
)

age = np.random.randint(18, 70, size=n)

# Annual income: right-skewed (like real income data), in thousands
annual_income = np.round(np.random.lognormal(mean=3.6, sigma=0.4, size=n) * 10, 1)

# Spending score 1-100, roughly correlated with income but with noise
spending_score = np.clip(
    (annual_income / annual_income.max()) * 70
    + np.random.normal(0, 15, size=n)
    + 15,
    1, 100
).round(1)

# Number of purchases correlated with spending score
num_purchases = np.clip(
    (spending_score / 10) + np.random.normal(0, 2, size=n), 0, None
).round().astype(int)

# Purchase amount roughly = num_purchases * avg basket value, with noise
purchase_amount = np.round(
    num_purchases * np.random.normal(45, 10, size=n) + np.random.normal(0, 20, size=n),
    2
)
purchase_amount = np.clip(purchase_amount, 0, None)

df = pd.DataFrame({
    "CustomerID": range(1001, 1001 + n),
    "Age": age,
    "Gender": genders,
    "Region": regions,
    "AnnualIncome_k": annual_income,
    "SpendingScore": spending_score,
    "NumPurchases": num_purchases,
    "PurchaseAmount": purchase_amount,
})

# Inject a few missing values (realistic messiness)
missing_idx = np.random.choice(df.index, size=8, replace=False)
df.loc[missing_idx, "AnnualIncome_k"] = np.nan

# Inject a few outliers
outlier_idx = np.random.choice(df.index, size=3, replace=False)
df.loc[outlier_idx, "PurchaseAmount"] = df["PurchaseAmount"].max() * np.random.uniform(3, 5, size=3)

df.to_csv("customer_data.csv", index=False)
print(f"customer_data.csv created with {len(df)} rows.")
print(df.head())
