import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("city_day.csv")

print("Shape before cleaning:", df.shape)
print("Columns:", df.columns)
print(df.head())
# ================= Missing Values =================
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Fill numeric columns with median
# Numeric columns
for col in df.select_dtypes(include=[np.number]):
    if df[col].isnull().sum() > 0:
        median_val = df[col].median()
        df[col] = df[col].fillna(median_val)   # ✅ Fixed
        print(f"Filled missing in {col} with median = {median_val}")

# Categorical columns
for col in df.select_dtypes(include=[object]):
    if df[col].isnull().sum() > 0:
        mode_val = df[col].mode()[0]
        df[col] = df[col].fillna(mode_val)     # ✅ Fixed
        print(f"Filled missing in {col} with mode = {mode_val}")


# ================= Remove Duplicates =================
df = df.drop_duplicates()

# ================= Fix Dates =================
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# ================= Standardize Text =================
df['City'] = df['City'].str.strip().str.lower()

# ================= Rename Columns =================
df.columns = df.columns.str.lower().str.replace(" ", "_")


# Save cleaned dataset
df.to_csv("city_day_cleaned.csv", index=False)

print("\nShape after cleaning:", df.shape)
print("Cleaned data saved as city_day_cleaned.csv")
