import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------------------
# Load Dataset
# ----------------------------------------
df = pd.read_csv("../data/HR_Job_Placement_Dataset.csv")

print("Dataset Shape:", df.shape)
print("\nDataset Info:")
print(df.info())
print("\nSummary Statistics:")
print(df.describe())

# Standardize column names (avoid case issues)
df.columns = df.columns.str.strip().str.lower()

# ----------------------------------------
# 1️⃣ Correlation Heatmap
# ----------------------------------------
plt.figure(figsize=(12, 8))
sns.heatmap(df.corr(numeric_only=True),
            annot=True,
            cmap="coolwarm",
            fmt=".2f")
plt.title("Correlation Heatmap of Numeric Features")
plt.show()

# ----------------------------------------
# 2️⃣ Interview Score vs Job Acceptance
# ----------------------------------------
if "interview_score" in df.columns and "placement_status" in df.columns:
    plt.figure(figsize=(8, 6))
    sns.boxplot(x="placement_status",
                y="interview_score",
                data=df)
    plt.title("Interview Score vs Job Acceptance")
    plt.xlabel("Placement Status")
    plt.ylabel("Interview Score")
    plt.show()

# ----------------------------------------
# 3️⃣ Skills Match % vs Placement
# ----------------------------------------
if "skills_match_percentage" in df.columns:
    plt.figure(figsize=(8, 6))
    sns.boxplot(x="placement_status",
                y="skills_match_percentage",
                data=df)
    plt.title("Skills Match % vs Job Acceptance")
    plt.xlabel("Placement Status")
    plt.ylabel("Skills Match Percentage")
    plt.show()

# ----------------------------------------
# 4️⃣ Company Tier vs Acceptance Rate
# ----------------------------------------
if "company_tier" in df.columns:
    tier_acceptance = (
        df.groupby("company_tier")["placement_status"]
        .mean()
        .reset_index()
    )

    plt.figure(figsize=(8, 6))
    sns.barplot(x="company_tier",
                y="placement_status",
                data=tier_acceptance)
    plt.title("Company Tier vs Acceptance Rate")
    plt.xlabel("Company Tier")
    plt.ylabel("Acceptance Rate")
    plt.show()

# ----------------------------------------
# 5️⃣ Experience vs Placement Probability
# ----------------------------------------
if "experience_years" in df.columns:
    plt.figure(figsize=(8, 6))
    sns.boxplot(x="placement_status",
                y="experience_years",
                data=df)
    plt.title("Experience vs Placement Probability")
    plt.xlabel("Placement Status")
    plt.ylabel("Experience Years")
    plt.show()

# ----------------------------------------
# 6️⃣ Competition Level vs Job Acceptance
# ----------------------------------------
if "competition_level" in df.columns:
    competition_acceptance = (
        df.groupby("competition_level")["placement_status"]
        .mean()
        .reset_index()
    )

    plt.figure(figsize=(8, 6))
    sns.barplot(x="competition_level",
                y="placement_status",
                data=competition_acceptance)
    plt.title("Competition Level vs Job Acceptance")
    plt.xlabel("Competition Level")
    plt.ylabel("Acceptance Rate")
    plt.show()
