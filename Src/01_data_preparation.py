import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

def load_and_explore_data():
    """ Step 1- load and explore the dataset"""
    print("Loading customer data...")
    df = pd.read_csv('data/customer_data.csv')

    print("Dataset Overview:")
    print(f"shape: {df.shape}")
    print(f"First 5 rows: {df.head()}")
    print(f"\n Data types:")
    print(df.info())
    print(f"\n Basic statistics:")
    print(df.describe())

    return df

def clean_data(df):
    """ Step 2- Data cleaning   """
    print("Cleaning data...")

    #check for missing values
    print(df.isnull().sum())

    #Handle missing values
    df_clean = df.copy()
    numerical_cols = df_clean.select_dtypes(include=[np.number]).columns
    categorical_cols = df_clean.select_dtypes(include=['object']).columns

    #fill numerical data wirh median
    df_clean[numerical_cols] = df_clean[numerical_cols].fillna(df_clean[numerical_cols].median())


    #fill categorical data with mode
    for col in categorical_cols:
        df_clean[col] = df_clean[col].fillna(df_clean[col].mode()[0])

    # remove duplicates
    df_clean = df_clean.drop_duplicates()

    print("Missing values after cleaning:")
    print(df_clean.isnull().sum())
    print(f"Data shape after cleaning: {df_clean.shape}")

    return df_clean

def exploratory_analysis(df):
    """Step 3- Exploratory data analysis"""
    print("Performing exploratory analysis...")

    #Set up the plotting data
    plt.style.use('default')
    sns.set_style('whitegrid')

    #Create visualizations
    fig , axes = plt.subplots(2,3, figsize=(18,12))

    #Age distribution
    sns.histplot(df["age"], bins = 30, kde = True, ax = axes[0,0])
    axes[0,0].set_title("Age Distribution")

    #Income distribution
    sns.histplot(df["annual_income"], bins = 30, kde = True, ax = axes[0,1])
    axes[0,1].set_title("Annual Income Distribution")

    #Spending score distribution
    sns.histplot(df["spending_score"], bins = 30, kde = True, ax = axes[0,2])
    axes[0,2].set_title("Spending Score Distribution")

    #Purchase frequency
    sns.histplot(df["purchase_frequency"], bins = 30, kde = True, ax = axes[1,0])
    axes[1,0].set_title("Purchase Frequency Distribution")

    #Average transaction value
    sns.histplot(df["avg_transaction_value"], bins = 30, kde = True, ax = axes[1,1])
    axes[1,1].set_title("Average Transaction Value ")

    #Gender distribution
    df["gender"].value_counts().plot(kind="bar", ax = axes[1,2])
    axes[1,2].set_title("Gender Distribution")
    axes[1,2].tick_params(axis="x", rotation=45)

    plt.tight_layout()
    plt.savefig('visualizations/data_distribution.png')
    plt.show()

    # Correlation Matrix
    numerical_df = df.select_dtypes(include=[np.number])
    plt.figure(figsize=(12,8))
    correlation_matrix = numerical_df.corr()
    sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", center=0,
                square=True, fmt='.2f')
    plt.title('Feature Correlation Matrix')
    plt.tight_layout()
    plt.savefig('visualizations/correlation_matrix.png', dpi=300, bbox_inches='tight')
    plt.show()

    return df

if __name__ == "__main__":
    # Create directories if they don't exist
    os.makedirs('data', exist_ok=True)
    os.makedirs('visualizations', exist_ok=True)

    df = load_and_explore_data()
    df_clean = clean_data(df)
    df_analysis = exploratory_analysis(df_clean)

    print("data preparation completed!")









