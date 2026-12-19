from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")  # Works in headless environments such as GitHub Codespaces
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "air_quality_survey_anonymized.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

df = pd.read_csv(DATA_PATH)

# Data cleaning and feature preparation
df["Age_Num"] = pd.to_numeric(
    df["Age"].astype(str).str.extract(r"(\d+)")[0], errors="coerce"
)
df["Family_Affected"] = pd.to_numeric(
    df["How many family members are affected by air pollution?"]
    .astype(str).str.extract(r"(\d+)")[0],
    errors="coerce",
).fillna(0).astype(int)

df["Where do you live?"] = (
    df["Where do you live?"].astype(str).str.strip().str.capitalize()
)
df["Family_Health_Issues"] = (
    df["Do any of your family members face health issues due to air pollution?"]
    .astype(str).str.strip().str.capitalize()
)

# Encode categorical responses for correlation analysis
quality_map = {"Good": 3, "Moderate": 2, "Poor": 1}
df["AQ_Score"] = (
    df["How would you rate the air quality in your area?"]
    .map(quality_map).fillna(2)
)

binary_map = {"Yes": 1, "No": 0, "Sometimes": 0.5, "Not sure": 0.5}
df["Awareness"] = (
    df["Are you aware of AQI (Air Quality Index)?"]
    .map(binary_map).fillna(0)
)
df["Check_AQI"] = (
    df["Do you check AQI before going outside?"]
    .map(binary_map).fillna(0)
)
df["Health_Binary"] = (
    df["Do any of your family members face health issues due to air pollution?"]
    .map(binary_map).fillna(0)
)

# 1. Age distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Age_Num"].dropna(), bins=10, kde=True)
plt.title("Age Distribution of Respondents")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "age_distribution.png", dpi=300)
plt.close()

# 2. Perceived main causes of air pollution
plt.figure(figsize=(7, 7))
cause_counts = df[
    "What do you think is the main cause of air pollution?"
].value_counts()
plt.pie(
    cause_counts, labels=cause_counts.index, autopct="%1.1f%%",
    startangle=140, wedgeprops={"edgecolor": "white"}
)
plt.title("Perceived Main Causes of Air Pollution")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "pollution_causes.png", dpi=300)
plt.close()

# 3. Average family members affected by age
plt.figure(figsize=(8, 5))
age_impact = df.groupby("Age_Num")["Family_Affected"].mean().sort_index()
plt.plot(age_impact.index, age_impact.values, marker="o", linewidth=2)
plt.title("Average Family Members Affected vs Age")
plt.ylabel("Average Members Affected")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "age_vs_family_impact.png", dpi=300)
plt.close()

# 4. Correlation heatmap
focus_cols = ["Awareness", "Check_AQI", "AQ_Score", "Health_Binary"]
focus_matrix = df[focus_cols].corr()
focus_matrix.columns = [
    "Knows AQI", "Checks AQI", "Air Quality", "Family Health Issues"
]
focus_matrix.index = focus_matrix.columns
plt.figure(figsize=(8, 6))
sns.heatmap(focus_matrix, annot=True, cmap="RdYlGn", fmt=".2f", linewidths=1)
plt.title("Correlation Between AQI Awareness and Health Indicators")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "correlation_heatmap.png", dpi=300)
plt.close()

# 5. Living area vs family health issues
plt.figure(figsize=(10, 6))
sns.countplot(
    data=df, x="Where do you live?", hue="Family_Health_Issues"
)
plt.title("Living Area vs Family Health Issues")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "living_area_vs_health.png", dpi=300)
plt.close()

# 6. Frequency of reported symptoms
plt.figure(figsize=(10, 5))
all_issues = (
    df["What health issues are caused by air pollution?"]
    .dropna().astype(str).str.split(";").explode().str.strip()
)
issue_data = all_issues.value_counts().sort_values()
issue_data.plot(kind="barh")
plt.title("Frequency of Health Symptoms Reported")
plt.xlabel("Total Count")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "health_symptoms.png", dpi=300)
plt.close()

print(f"Analysis complete. Charts saved in: {OUTPUT_DIR}")
