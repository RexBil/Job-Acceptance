
Project Run instruction 
1. source venv/bin/activate
2. python -m venv venv
3. pip install -r requirements.txt
4. python train.py
5. streamlit run dashboard/main.py

Job-Acceptance-Prediction-System

🚀 Project Overview

The HR Job Acceptance Prediction System is a business-focused analytics and machine learning project designed to predict whether a candidate will accept a job offer.
This project integrates:
* Data Cleaning & Preprocessing
* Feature Engineering
* Exploratory Data Analysis (EDA)
* Machine Learning Modeling
* SQL Database Integration
* Interactive Streamlit Dashboard
The system helps HR teams make data-driven hiring decisions by identifying high-potential and high-risk candidates.

🎯 Business Objective

To predict job acceptance probability and provide actionable insights to:
* Improve placement success rate
* Reduce offer dropouts
* Identify high-risk candidates early
* Support recruitment analytics

📂 Dataset Description

The dataset contains candidate-level information including:
* Academic Performance (SSC, HSC, Degree %)
* Technical Score
* Aptitude Score
* Communication Score
* Skills Match Percentage
* Certifications Count
* Years of Experience
* Company Tier
* Competition Level
* Status (Placed / Not Placed)
Target Variable:
🧹 Data Preprocessing

Key steps performed:
* Missing value handling (median for numeric, mode for categorical)
* Duplicate removal
* Column standardization
* Categorical encoding (One-Hot Encoding)
* Feature scaling (StandardScaler)
* Logical consistency validation

🏗 Feature Engineering

Derived features include:
* Interview Composite Score(Technical + Aptitude + Communication) / 3
* Academic Average Score(SSC + HSC + Degree) / 3
* Experience Category (Fresher / Junior / Senior)
* Skills Match Level (Low / Medium / High)
* Placement Probability Score (Weighted index)

📊 Exploratory Data Analysis (EDA)

Business-driven analysis includes:
* Academic performance vs placement
* Skills match vs interview performance
* Certification impact on placement
* Company tier vs acceptance rate
* Experience vs placement probability
* Correlation heatmap of numeric features
Key Insight: Interview performance and skills match are strong predictors of placement success.

🤖 Machine Learning Model

Model Used:
* Logistic Regression (Binary Classification)
Target:
Evaluation Metrics:
* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC
Why Logistic Regression?
* Interpretable
* Suitable for business decisions
* Provides probability outputs

🗄 SQL Integration

Cleaned data is stored in MySQL using SQLAlchemy.
Features:
* Structured schema
* Scalable reporting
* Aggregation queries
* Placement rate computation
