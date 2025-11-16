import pandas as pd
import os


def create_features(df):
    """Add simple engineered features"""
    df_eng = df.copy()

    # Example: Recency score (lower = more recent)
    max_recency = df_eng['days_since_last_purchase'].max()
    df_eng['recency_score'] = max_recency - df_eng['days_since_last_purchase']

    # Example: Simple CLV proxy = avg_transaction_value * purchase_frequency
    df_eng['clv'] = df_eng['avg_transaction_value'] * df_eng['purchase_frequency']

    # Save
    os.makedirs('data', exist_ok=True)
    df_eng.to_csv('data/customer_data_engineered.csv', index=False)
    return df_eng


if __name__ == "__main__":
    df = pd.read_csv('data/customer_data.csv')
    df_eng = create_features(df)
    print("Feature engineering completed!")