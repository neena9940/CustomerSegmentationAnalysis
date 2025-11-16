{\rtf1\ansi\ansicpg1252\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;\f1\fnil\fcharset0 AppleColorEmoji;\f2\fnil\fcharset0 HelveticaNeue;
\f3\fnil\fcharset128 HiraginoSans-W3;\f4\fnil\fcharset0 LucidaGrande;}
{\colortbl;\red255\green255\blue255;\red33\green33\blue41;\red255\green255\blue255;}
{\*\expandedcolortbl;;\cssrgb\c17255\c17255\c21176;\cssrgb\c100000\c100000\c100000;}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 # Customer Segmentation Analysis\
\
![Customer Segmentation Dashboard](visualizations/customer_segmentation_dashboard.png)\
\
A complete customer segmentation pipeline that identifies 5 distinct customer personas using K-Means clustering and provides actionable marketing insights.\
\
## 
\f1 \uc0\u55356 \u57263 
\f0  Project Overview\
- **Objective**: Segment 10,000 customers into actionable marketing personas\
- **Methodology**: K-Means clustering with PCA visualization\
- **Key Features**: Income, spending behavior, purchase frequency, CLV, recency\
- **Optimal Clusters**: 5 (Silhouette Score: 0.49)\
\
## 
\f1 \uc0\u55357 \u56421 
\f0  Customer Personas\
1. **High-Value Loyalists** (23%) - Affluent, frequent high-value purchasers\
2. **Budget-Conscious Enthusiasts** (21%) - Value-seeking, price-sensitive shoppers  \
3. **Young & Active Shoppers** (18%) - Trend-conscious, frequent buyers\
4. **Cautious Spenders** (19%) - Conservative, research-heavy purchasers\
5. **Moderate Mainstream** (19%) - Balanced, average customers\
\
## 
\f1 \uc0\u55357 \u56522 
\f0  Interactive Dashboard\
Explore the interactive dashboard:\
- [Jupyter Notebook](08_dashboard_creation.ipynb)\
- [Standalone HTML](visualizations/customer_segmentation_dashboard.html)\
\
## \uc0\u55357 \u56520  Results Preview\
![Cluster Distribution](visualizations/cluster_distribution.png)\
*Customer distribution across 5 segments*\
\
## 
\f1 \uc0\u55357 \u56513 
\f0  Project Structure\
\
\pard\pardeftab720\sa240\partightenfactor0

\f2\fs32 \AppleTypeServices\AppleTypeServicesF65539 \cf2 \cb3 \expnd0\expndtw0\kerning0
CustomerSegmentationAnalysis/\

\f3 \AppleTypeServices \'84\'a5
\f2 \AppleTypeServices\AppleTypeServicesF65539 \uc0\u9472 \u9472  data/                    # Input and output datasets\

\f3 \AppleTypeServices \'84\'a5
\f2 \AppleTypeServices\AppleTypeServicesF65539 \uc0\u9472 \u9472  models/                  # Trained models and scalers\

\f3 \AppleTypeServices \'84\'a5
\f2 \AppleTypeServices\AppleTypeServicesF65539 \uc0\u9472 \u9472  visualizations/          # All plots and dashboard\

\f3 \AppleTypeServices \'84\'a5
\f2 \AppleTypeServices\AppleTypeServicesF65539 \uc0\u9472 \u9472  *.ipynb                  # Jupyter notebooks (step-by-step analysis)\

\f3 \AppleTypeServices \'84\'a5
\f2 \AppleTypeServices\AppleTypeServicesF65539 \uc0\u9472 \u9472  CUSTOMER_SEGMENTATION_REPORT.md  # Final comprehensive report\

\f3 \AppleTypeServices \'84\'a5
\f2 \AppleTypeServices\AppleTypeServicesF65539 \uc0\u9472 \u9472  requirements.txt         # Python dependencies\
\uc0\u9492 \u9472 \u9472  README.md                # This file
\f0\fs24 \AppleTypeServices \cf0 \cb1 \kerning1\expnd0\expndtw0 \
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0
\cf0 \
\
## 
\f1 \uc0\u55357 \u56960 
\f0  How to Run\
1. Clone this repository\
2. Install dependencies: `pip install -r requirements.txt`\
3. Run notebooks in order (05 
\f4 \uc0\u8594 
\f0  09)\
4. View interactive dashboard: `08_dashboard_creation.ipynb`\
\
## 
\f1 \uc0\u55357 \u56522 
\f0  Key Results\
- **Silhouette Score**: 0.49 (good cluster separation)\
- **PCA Variance**: 70% retained in 2D visualization\
- **Balanced Segments**: 18-23% per cluster (all actionable)\
\
## 
\f1 \uc0\u55357 \u56516 
\f0  Final Report\
Read the complete analysis: [CUSTOMER_SEGMENTATION_REPORT.md](CUSTOMER_SEGMENTATION_REPORT.md)\
\
## 
\f1 \uc0\u55357 \u57056 \u65039 
\f0  Technologies Used\
- Python, pandas, scikit-learn, matplotlib, seaborn, plotly\
- Jupyter Notebook, K-Means Clustering, PCA}