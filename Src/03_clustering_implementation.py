import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import joblib


def find_optimal_clusters(X_scaled, max_k=10):
    """Step 5: Find optimal number of clusters using elbow method"""
    print("Finding optimal number of clusters...")

    inertia = []
    silhouette_scores = []
    K_range = range(2, max_k + 1)

    for k in K_range:
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        kmeans.fit(X_scaled)
        inertia.append(kmeans.inertia_)

        # Calculate silhouette score
        if k > 1:  # Silhouette score requires at least 2 clusters
            silhouette_avg = silhouette_score(X_scaled, kmeans.labels_)
            silhouette_scores.append(silhouette_avg)
            print(f"k={k}, Inertia: {kmeans.inertia_:.2f}, Silhouette: {silhouette_avg:.3f}")

    # Plot elbow curve
    plt.figure(figsize=(15, 5))

    plt.subplot(1, 2, 1)
    plt.plot(K_range, inertia, 'bx-', linewidth=2, markersize=8)
    plt.xlabel('Number of Clusters (k)')
    plt.ylabel('Inertia')
    plt.title('Elbow Method for Optimal k')
    plt.axvline(x=5, color='red', linestyle='--', alpha=0.7, label='Suggested k=5')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Plot silhouette scores
    plt.subplot(1, 2, 2)
    plt.plot(range(2, max_k + 1), silhouette_scores, 'go-', linewidth=2, markersize=8)
    plt.xlabel('Number of Clusters (k)')
    plt.ylabel('Silhouette Score')
    plt.title('Silhouette Analysis for Optimal k')
    plt.axvline(x=5, color='red', linestyle='--', alpha=0.7, label='Suggested k=5')
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('visualizations/optimal_clusters.png', dpi=300, bbox_inches='tight')
    plt.show()

    return K_range, inertia, silhouette_scores


def perform_clustering(X_scaled, n_clusters=5):
    """Step 6: Perform K-means clustering"""
    print(f"Performing K-means clustering with {n_clusters} clusters...")

    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(X_scaled)

    # Calculate final silhouette score
    silhouette_avg = silhouette_score(X_scaled, clusters)
    print(f"Final silhouette score: {silhouette_avg:.3f}")

    return kmeans, clusters


def save_clustering_results(df, clusters, kmeans, scaler):
    """Save clustering results and model"""
    print("Saving clustering results...")

    # Add cluster labels to dataframe
    df_clustered = df.copy()
    df_clustered['cluster'] = clusters

    # Save results
    df_clustered.to_csv('data/customer_data_clustered.csv', index=False)

    # Save models
    joblib.dump(kmeans, 'models/kmeans_model.pkl')
    joblib.dump(scaler, 'models/scaler.pkl')

    # Print cluster distribution
    cluster_distribution = df_clustered['cluster'].value_counts().sort_index()
    print("\nCluster Distribution:")
    for cluster_id, count in cluster_distribution.items():
        percentage = (count / len(df_clustered)) * 100
        print(f"Cluster {cluster_id}: {count} customers ({percentage:.1f}%)")

    return df_clustered


if __name__ == "__main__":
    import os

    os.makedirs('models', exist_ok=True)

    # Load engineered data
    df_engineered = pd.read_csv('data/customer_data_engineered.csv')
    features = ['age', 'annual_income', 'spending_score', 'purchase_frequency',
                'avg_transaction_value', 'days_since_last_purchase', 'total_purchase']

    X = df_engineered[features]

    # Scale features (you might want to load the scaler from previous step)
    from sklearn.preprocessing import StandardScaler

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Find optimal clusters
    K_range, inertia, silhouette_scores = find_optimal_clusters(X_scaled)

    # Perform clustering with 5 clusters
    kmeans, clusters = perform_clustering(X_scaled, n_clusters=5)

    # Save results
    df_clustered = save_clustering_results(df_engineered, clusters, kmeans, scaler)

    print("Clustering implementation completed!")
