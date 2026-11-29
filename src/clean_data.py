
from pathlib import Path
import pandas as pd

# 1. Locate the main project folder
PROJECT_DIR = Path(__file__).resolve().parents[1]

# 2. Define input and output file paths
input_file = PROJECT_DIR / "data" / "raw" / "startup.csv"

output_file = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "cleaned_startup.csv"
)

# 3. Check whether the original dataset exists
if not input_file.exists():
    raise FileNotFoundError(
        f"Dataset not found: {input_file}"
    )

# 4. Load original dataset
df = pd.read_csv(input_file)

print("Original dataset shape:", df.shape)

# 5. Remove unnecessary spaces from column names
df.columns = df.columns.str.strip()

print("\nOriginal columns:")
print(df.columns.tolist())

# 6. Standardise column names
column_mapping = {
    "RD_Spend": "rd_spend",
    "Administration": "administration",
    "Marketing_Spend": "marketing_spend",
    "State": "state",
    "Profit": "profit"
}

df = df.rename(columns=column_mapping)

# 7. Check required columns
required_columns = [
    "rd_spend",
    "administration",
    "marketing_spend",
    "state",
    "profit"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

# 8. Select the five project columns
df = df[required_columns].copy()

# 9. Convert numerical columns
numeric_columns = [
    "rd_spend",
    "administration",
    "marketing_spend",
    "profit"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

# 10. Clean State values
df["state"] = (
    df["state"]
    .astype("string")
    .str.strip()
)

df["state"] = df["state"].replace("", pd.NA)

# 11. Find and remove exact duplicate records
duplicates = df.duplicated().sum()

print("\nDuplicate records found:", duplicates)

df = df.drop_duplicates()

# 12. Check missing and invalid values
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Stop rather than silently removing incomplete records
if df[required_columns].isnull().any().any():
    print("\nRows requiring attention:")
    print(df[df[required_columns].isnull().any(axis=1)])

    raise ValueError(
        "Missing or invalid values found. "
        "Review these records before saving."
    )

# 13. Check dataset shape
print("\nCleaned dataset shape:", df.shape)

# 14. Save cleaned dataset
output_file.parent.mkdir(
    parents=True,
    exist_ok=True
)

df.to_csv(
    output_file,
    index=False
)

print("\nDATA CLEANING COMPLETED!")
print("Cleaned dataset saved at:")
print(output_file)

print("\nCleaned dataset preview:")
print(df.head())
