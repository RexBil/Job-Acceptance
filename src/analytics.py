import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def analyst_eda(df):

    df = df.copy()
    df.columns = df.columns.str.strip().str.lower()

    # Convert target to numeric if needed
    if df["status"].dtype == "object":
        df["status"] = df["status"].map({"Placed": 1, "Not Placed": 0})

    print("Dataset Shape:", df.shape)
    print("\nBasic Statistics:\n", df.describe())

    # =====================================================
    # 1️⃣ Academic Scores vs Placement Outcome
    # =====================================================
    plt.figure(figsize=(6,4))
    sns.boxplot(x="status", y="academic_percentage", data=df)
    plt.title("Academic Score vs Placement")
    plt.show()

    # =====================================================
    # 2️⃣ Skills Match vs Interview Performance
    # =====================================================
    plt.figure(figsize=(6,4))
    sns.scatterplot(x="skills_match_percentage",
                    y="interview_score",
                    hue="status",
                    data=df)
    plt.title("Skills Match vs Interview Performance")
    plt.show()

    # =====================================================
    # 3️⃣ Certification Impact on Job Acceptance
    # =====================================================
    if "certifications" in df.columns:
        plt.figure(figsize=(6,4))
        sns.barplot(x="certifications", y="status", data=df)
        plt.title("Certification Impact on Placement")
        plt.show()

    # =====================================================
    # 4️⃣ Acceptance Rate by Company Tier
    # =====================================================
    if "company_tier" in df.columns:
        placement_rate = df.groupby("company_tier")["status"].mean()
        placement_rate.plot(kind="bar", figsize=(6,4))
        plt.title("Acceptance Rate by Company Tier")
        plt.ylabel("Placement Rate")
        plt.show()

    # =====================================================
    # 5️⃣ Experience vs Placement Success
    # =====================================================
    if "experience_years" in df.columns:
        plt.figure(figsize=(6,4))
        sns.boxplot(x="status", y="experience_years", data=df)
        plt.title("Experience vs Placement")
        plt.show()

    # =====================================================
    # 6️⃣ Interview Score vs Placement Probability
    # =====================================================
    plt.figure(figsize=(6,4))
    sns.histplot(df, x="interview_score", hue="status",
                 bins=20, kde=True)
    plt.title("Interview Score Distribution by Placement")
    plt.show()

    # =====================================================
    # 7️⃣ Employability Test Score Analysis
    # =====================================================
    if "employability_test_score" in df.columns:
        plt.figure(figsize=(6,4))
        sns.boxplot(x="status", y="employability_test_score", data=df)
        plt.title("Employability Test Score vs Placement")
        plt.show()

    # =====================================================
    # 8️⃣ Correlation Analysis
    # =====================================================
    plt.figure(figsize=(10,6))
    sns.heatmap(df.corr(numeric_only=True),
                annot=True,
                cmap="coolwarm")
    plt.title("Correlation Heatmap")
    plt.show()
