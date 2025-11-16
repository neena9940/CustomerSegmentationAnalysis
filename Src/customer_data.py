import pandas as pd
import numpy as np

# Create synthetic customer data
np.random.seed(42)
n_customers = 10000

data = {
    'customer_id' : range(1, n_customers+ 1),
    'age' : np.random.randint(18, 70, n_customers),
    'annual_income' : np.random.normal(60000, 20000, n_customers).astype(int),
    'spending_score' : np.random.randint(1, 100, n_customers),
    'purchase_frequency' : np.random.poisson(5, n_customers),
    'avg_transaction_value' : np.random.normal(120, 40, n_customers).astype(int),
    'days_since_last_purchase' : np.random.exponential(30, n_customers).astype(int),
    'total_purchase' : np.random.poisson(25, n_customers),
    'gender' : np.random.choice(['male', 'female'], n_customers, p=[0.48, 0.52]),
    'region' : np.random.choice(['North', 'South', 'West', 'East'], n_customers)
}

#Create some realistic patterns
df = pd.DataFrame(data)

print(df.head())
print(df.describe())
print(df.info())

# Adjust patterns to create natural clusters
# High-income, high-spending segment
mask_high = (df['annual_income'] > 80000) & (df['spending_score'] > 70)
df.loc[mask_high, 'purchase_frequency'] = np.random.poisson(12, mask_high.sum())
df.loc[mask_high, 'avg_transaction_value'] = np.random.normal(250, 50, mask_high.sum()).astype(int)

 #Low-income, bargain hunters
mask_low = (df['annual_income'] < 40000) & (df['spending_score'] > 60)
df.loc[mask_low, 'purchase_frequency'] = np.random.poisson(8, mask_low.sum())
df.loc[mask_low, 'avg_transaction_value'] = np.random.normal(60, 20, mask_low.sum()).astype(int)

# Save to CSV
df.to_csv('customer_data.csv', index=False)
print("Dataset created with shape:", df.shape)