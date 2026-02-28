import pandas as pd
import numpy as np


def create_features(df):

    df = df.copy()

    # Standardize column names (avoid case issues)
    df.columns = df.columns.str.strip().str.lower()

    # =====================================================
    # 1️⃣ Experience Category
    # =====================================================
    if "experience_years" in df.columns:
        df["experience_category"] = df["experience_years"].apply(
            lambda x: "fresher" if x == 0
            else "junior" if x <= 3
            else "senior"
        )

    # =====================================================
    # 2️⃣ Academic Performance Band
    # =====================================================
    if "academic_percentage" in df.columns:
        df["academic_band"] = pd.cut(
            df["academic_percentage"],
            bins=[0, 60, 75, 100],
            labels=["low", "medium", "high"]
        )

    # =====================================================
    # 3️⃣ Skills Match Level
    # =====================================================
    if "skills_match_percentage" in df.columns:
        df["skills_match_level"] = pd.cut(
            df["skills_match_percentage"],
            bins=[0, 50, 75, 100],
            labels=["low", "medium", "high"]
        )

    # =====================================================
    # 4️⃣ Interview Performance Category
    # =====================================================
    if "interview_score" in df.columns:
        df["interview_performance"] = pd.cut(
            df["interview_score"],
            bins=[0, 50, 75, 100],
            labels=["poor", "average", "excellent"]
        )

    # =====================================================
    # 5️⃣ Placement Probability Score (Derived Metric)
    # =====================================================
    # This is a synthetic analytical score combining key drivers

    if all(col in df.columns for col in 
           ["academic_percentage",
            "skills_match_percentage",
            "interview_score"]):

        df["placement_probability_score"] = (
            0.3 * df["academic_percentage"] +
            0.3 * df["skills_match_percentage"] +
            0.4 * df["interview_score"]
        ) / 100  # Normalize to 0–1 scale

    return df
