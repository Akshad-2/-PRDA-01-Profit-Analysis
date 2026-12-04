
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_startup.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_PATH)

# 1. Descriptive statistics
df.describe().to_csv(
    OUTPUT_DIR / "descriptive_statistics.csv"
)

# 2. Correlation matrix
df.select_dtypes(include="number").corr().to_csv(
    OUTPUT_DIR / "correlation_matrix.csv"
)

# 3. State-wise summary
state_summary = df.groupby("state").agg(
    Startup_Count=("profit", "count"),
    Average_Profit=("profit", "mean"),
    Total_Profit=("profit", "sum"),
    Average_RD_Spend=("rd_spend", "mean"),
    Average_Marketing_Spend=("marketing_spend", "mean"),
    Average_Administration=("administration", "mean")
).reset_index()

state_summary.to_csv(
    OUTPUT_DIR / "state_summary.csv",
    index=False
)

print("All report tables exported successfully!")
print("Files saved in:", OUTPUT_DIR)
