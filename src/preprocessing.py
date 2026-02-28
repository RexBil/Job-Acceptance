
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler

# -----------------------------------------
# 1️⃣ DATA CLEANING FUNCTION
# -----------------------------------------

def clean_data(df):

    df = df.copy()

    # Standardize column names
    df.columns = df.columns.str.strip().str.lower()

    # Remove duplicates
    df = df.drop_duplicates()

    # -------------------------------
    # Fix inconsistent categorical labels
    # -------------------------------

    if "status" in df.columns:
        df["status"] = df["status"].str.strip().str.title()

    if "gender" in df.columns:
        df["gender"] = df["gender"].str.strip().str.title()

    # Convert Yes/No columns to consistent format
    yes_no_cols = [
        "career_switch_willingness",
        "relevant_experience",
        "layoff_history",
        "relocation_willingness",
        "bond_requirement",
        "internship_experience"
    ]

    for col in yes_no_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.title()
            df[col] = df[col].replace({
                "Yes": "Yes",
                "No": "No",
                "Y": "Yes",
                "N": "No",
                "1": "Yes",
                "0": "No"
            })

    # -------------------------------
    # Handle Missing Values
    # -------------------------------

    # Numeric → Median (robust to outliers)
    numeric_cols = df.select_dtypes(include=np.number).columns
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())

    # Categorical → Mode
    categorical_cols = df.select_dtypes(include="object").columns
    for col in categorical_cols:
        df[col] = df[col].fillna(df[col].mode()[0])

    # -------------------------------
    # Logical Consistency Checks
    # -------------------------------

    # Percentages should be between 0 and 100
    percentage_cols = [
        "ssc_percentage",
        "hsc_percentage",
        "degree_percentage",
        "skills_match_percentage"
    ]

    for col in percentage_cols:
        if col in df.columns:
            df[col] = df[col].clip(0, 100)

    # Experience cannot be negative
    if "years_of_experience" in df.columns:
        df["years_of_experience"] = df["years_of_experience"].clip(lower=0)

    # Employment gap cannot be negative
    if "employment_gap_months" in df.columns:
        df["employment_gap_months"] = df["employment_gap_months"].clip(lower=0)

    return df


# -----------------------------------------
# 2️⃣ ENCODING + SCALING FUNCTION
# -----------------------------------------
def encode_scale_data(df, target_column="status"):

    df = df.copy()
    df.columns = df.columns.str.strip().str.lower()
    target_column = target_column.lower()

    if target_column not in df.columns:
        raise ValueError(
            f"{target_column} not found in dataset. "
            f"Available columns: {df.columns.tolist()}"
        )

    # -------------------------------
    # TARGET ENCODING
    # -------------------------------

    y = df[target_column].map({
        "Placed": 1,
        "Not Placed": 0
    })

    X = df.drop(columns=[target_column])

    # 🔥 IMPORTANT FIX
    # Convert categorical dtype to string
    for col in X.select_dtypes(include=["object", "category"]).columns:
        X[col] = X[col].astype(str)

    # -------------------------------
    # ONE HOT ENCODING (ALL CATEGORICAL)
    # -------------------------------

    X = pd.get_dummies(X, drop_first=True)

    # -------------------------------
    # SCALING NUMERIC COLUMNS
    # -------------------------------

    scaler = StandardScaler()

    numeric_cols = X.select_dtypes(include=np.number).columns
    X[numeric_cols] = scaler.fit_transform(X[numeric_cols])

    return X, y, scaler
