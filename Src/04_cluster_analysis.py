import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.decomposition import PCA
import joblib
from sklearn.preprocessing import StandardScaler


def apply_pca_visualization(X_scaled, clusters):
    """Step 7: Apply PCA for 2D visualization"""
    print("Applying PCA for visualization...")

    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X_scaled)

    # Create PCA dataframe
    pca_df = pd.DataFrame(X_pca, columns=['PC1', 'PC2'])
    pca_df['cluster'] = clusters

    print(f"Explained variance ratio: {pca.explained_variance_ratio_}")
    print(f"Total explained variance: {sum(pca.explained_variance_ratio_):.2f}")

    return pca_df, pca


def visualize_clusters(pca_df, df_clustered):
    """Create cluster visualizations"""
    print("Creating cluster visualizations...")

    # 1. PCA scatter plot
    plt.figure(figsize=(12, 8))
    scatter = plt.scatter(pca_df['PC1'], pca_df['PC2'],
                          c=pca_df['cluster'], cmap='tab10', alpha=0.7, s=50)
    plt.colorbar(scatter, label='Cluster')
    plt.xlabel(f'Principal Component 1')
    plt.ylabel(f'Principal Component 2')
    plt.title('Customer Segments Visualization (PCA)')
    plt.grid(True, alpha=0.3)
    plt.savefig('visualizations/pca_clusters.png', dpi=300, bbox_inches='tight')
    plt.show()

    # 2. Cluster distribution
    plt.figure(figsize=(10, 6))
    cluster_counts = df_clustered['cluster'].value_counts().sort_index()
    colors = plt.cm.tab10(range(len(cluster_counts)))

    bars = plt.bar(cluster_counts.index, cluster_counts.values, color=colors, alpha=0.7)
    plt.xlabel('Cluster')
    plt.ylabel('Number of Customers')
    plt.title('Customer Distribution Across Clusters')

    # Add count labels on bars
    for bar, count in zip(bars, cluster_counts.values):
        plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 10,
                 f'{count}', ha='center', va='bottom')

    plt.grid(True, alpha=0.3)
    plt.savefig('visualizations/cluster_distribution.png', dpi=300, bbox_inches='tight')
    plt.show()


def analyze_cluster_profiles(df_clustered):
    """Step 8: Analyze cluster characteristics"""
    print("Analyzing cluster profiles...")

    # Key features for profiling
    key_features = ['age', 'annual_income', 'spending_score', 'purchase_frequency',
                    'avg_transaction_value', 'clv', 'recency_score', 'total_purchase']

    # Calculate cluster statistics
    cluster_profile = df_clustered.groupby('cluster')[key_features].agg(['mean', 'std']).round(2)

    print("Cluster Profiles (Mean values):")
    print(cluster_profile.xs('mean', axis=1, level=1))

    # Create visualization of cluster characteristics
    fig, axes = plt.subplots(3, 3, figsize=(18, 15))
    axes = axes.ravel()

    for i, feature in enumerate(key_features[:9]):  # Show first 9 features
        sns.boxplot(data=df_clustered, x='cluster', y=feature, ax=axes[i])
        axes[i].set_title(f'{feature} by Cluster')
        axes[i].tick_params(axis='x', rotation=45)

    # Remove empty subplots
    for i in range(len(key_features[:9]), 9):
        fig.delaxes(axes[i])

    plt.tight_layout()
    plt.savefig('visualizations/cluster_characteristics.png', dpi=300, bbox_inches='tight')
    plt.show()

    return cluster_profile


def create_cluster_personas(df_clustered, cluster_profile):
    """Create meaningful cluster personas and descriptions"""
    print("Creating cluster personas...")

    personas = {}

    for cluster_id in range(5):
        cluster_data = df_clustered[df_clustered['cluster'] == cluster_id]

        # Determine persona based on characteristics
        avg_income = cluster_data['annual_income'].mean()
        avg_spending = cluster_data['spending_score'].mean()
        avg_age = cluster_data['age'].mean()
        avg_frequency = cluster_data['purchase_frequency'].mean()

        # Create persona description
        if avg_income > 70000 and avg_spending > 70:
            persona_name = "High-Value Loyalists"
            description = "Affluent customers who frequently make high-value purchases"
        elif avg_income < 45000 and avg_spending > 65:
            persona_name = "Budget-Conscious Enthusiasts"
            description = "Value-seeking customers who love shopping but are price-sensitive"
        elif avg_age < 35 and avg_frequency > 7:
            persona_name = "Young & Active Shoppers"
            description = "Young customers who shop frequently and are trend-conscious"
        elif avg_income > 60000 and avg_spending < 50:
            persona_name = "Cautious Spenders"
            description = "Wealthy but conservative shoppers who carefully consider purchases"
        else:
            persona_name = "Moderate Mainstream"
            description = "Average customers with balanced spending habits"

        personas[cluster_id] = {
            'name': persona_name,
            'description': description,
            'size': len(cluster_data),
            'size_percentage': (len(cluster_data) / len(df_clustered)) * 100,
            'key_characteristics': {
                'avg_age': avg_age,
                'avg_income': avg_income,
                'avg_spending_score': avg_spending,
                'avg_purchase_frequency': avg_frequency
            }
        }

    return personas


def print_persona_insights(personas):
    """Print detailed persona insights"""
    print("\n" + "=" * 60)
    print("CUSTOMER SEGMENT PERSONAS")
    print("=" * 60)

    for cluster_id, persona in personas.items():
        print(f"\n🎯 CLUSTER {cluster_id}: {persona['name']}")
        print("-" * 50)
        print(f"Description: {persona['description']}")
        print(f"Size: {persona['size']} customers ({persona['size_percentage']:.1f}%)")
        print("Key Characteristics:")
        for char, value in persona['key_characteristics'].items():
            print(f"  • {char.replace('avg_', '').replace('_', ' ').title()}: {value:.1f}")


if __name__ == "__main__":
    # Load clustered data
    df_clustered = pd.read_csv('data/customer_data_clustered.csv')

    # Load scaled features (you might need to recreate this)
    features = ['age', 'annual_income', 'spending_score', 'purchase_frequency',
                'avg_transaction_value', 'days_since_last_purchase', 'total_purchase']
    X = df_clustered[features]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    clusters = df_clustered['cluster'].values

    # Apply PCA and visualize
    pca_df, pca = apply_pca_visualization(X_scaled, clusters)
    visualize_clusters(pca_df, df_clustered)

    # Analyze clusters
    cluster_profile = analyze_cluster_profiles(df_clustered)
    personas = create_cluster_personas(df_clustered, cluster_profile)

    # Print insights
    print_persona_insights(personas)

    print("Cluster analysis completed!")