
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Locate project directory
PROJECT_DIR = Path(__file__).resolve().parents[1]

# Load cleaned dataset
DATA_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "cleaned_startup.csv"
)

df = pd.read_csv(DATA_FILE)

# Create output folder
OUTPUT_DIR = PROJECT_DIR / "outputs" / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Set graph appearance
sns.set_theme(style="whitegrid")

# Check dataset
print("\n========== EDA ANALYSIS ==========")

print("\nDataset shape:")
print(df.shape)

print("\nFirst five records:")
print(df.head())

print("\nStatistical summary:")
print(df.describe())

# State-wise profit analysis
print("\nAverage profit by state:")
print(
    df.groupby("state")["profit"]
      .mean()
      .sort_values(ascending=False)
)

# 1. Profit distribution
plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="profit",
    kde=True
)

plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Number of Startups")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "01_profit_distribution.png")
plt.show()
plt.close()

# 2. R&D Spend vs Profit
plt.figure(figsize=(9, 5))

sns.regplot(
    data=df,
    x="rd_spend",
    y="profit",
    scatter_kws={"alpha": 0.7}
)

plt.title("R&D Spend vs Profit")
plt.xlabel("R&D Spend")
plt.ylabel("Profit")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "02_rd_vs_profit.png")
plt.show()
plt.close()

# 3. Administration vs Profit
plt.figure(figsize=(9, 5))

sns.regplot(
    data=df,
    x="administration",
    y="profit",
    scatter_kws={"alpha": 0.7}
)

plt.title("Administration vs Profit")
plt.xlabel("Administration Spend")
plt.ylabel("Profit")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "03_administration_vs_profit.png")
plt.show()
plt.close()

# 4. Marketing Spend vs Profit
plt.figure(figsize=(9, 5))

sns.regplot(
    data=df,
    x="marketing_spend",
    y="profit",
    scatter_kws={"alpha": 0.7}
)

plt.title("Marketing Spend vs Profit")
plt.xlabel("Marketing Spend")
plt.ylabel("Profit")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "04_marketing_vs_profit.png")
plt.show()
plt.close()

# 5. Correlation heatmap
numeric_columns = [
    "rd_spend",
    "administration",
    "marketing_spend",
    "profit"
]

correlation = df[numeric_columns].corr()

plt.figure(figsize=(9, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Heatmap")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "05_correlation_heatmap.png")
plt.show()
plt.close()

# 6. Profit by State
plt.figure(figsize=(9, 5))

sns.boxplot(
    data=df,
    x="state",
    y="profit"
)

plt.title("Profit Distribution by State")
plt.xlabel("State")
plt.ylabel("Profit")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "06_profit_by_state.png")
plt.show()
plt.close()

print("\nEDA COMPLETED SUCCESSFULLY!")

print("All six charts saved in:")
print(OUTPUT_DIR)
