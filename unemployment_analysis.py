# CodeAlpha Data Science Internship - Task 2
# Unemployment Analysis with Python

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

DATA_URL = "https://raw.githubusercontent.com/deepanshudagdi/Unemployment-in-India/main/Unemployment%20in%20India.csv"
LOCAL_FILE = Path("Unemployment in India.csv")

# 1. Load dataset
if LOCAL_FILE.exists():
    df = pd.read_csv(LOCAL_FILE)
else:
    df = pd.read_csv(DATA_URL)

print("\nDataset Shape:", df.shape)
print("\nFirst 5 Rows:")
print(df.head())
print("\nColumns:")
print(df.columns.tolist())

# 2. Clean column names
df.columns = [str(c).strip() for c in df.columns]

# Normalize common column-name variations
rename_map = {}
for col in df.columns:
    clean = col.strip()
    if clean.lower() == "region":
        rename_map[col] = "Region"
    elif clean.lower() == "date":
        rename_map[col] = "Date"
    elif "estimated unemployment rate" in clean.lower():
        rename_map[col] = "Estimated Unemployment Rate (%)"
    elif "estimated employed" in clean.lower():
        rename_map[col] = "Estimated Employed"
    elif "estimated labour participation rate" in clean.lower():
        rename_map[col] = "Estimated Labour Participation Rate (%)"
    elif clean.lower() == "area":
        rename_map[col] = "Area"
df.rename(columns=rename_map, inplace=True)

# Convert date and numeric columns
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")
numeric_cols = [
    "Estimated Unemployment Rate (%)",
    "Estimated Employed",
    "Estimated Labour Participation Rate (%)"
]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

df.dropna(subset=["Date", "Region", "Estimated Unemployment Rate (%)"], inplace=True)

print("\nDataset Shape After Cleaning:", df.shape)
print("\nSummary Statistics:")
print(df[numeric_cols].describe())

# 3. Overall unemployment trend
monthly = (
    df.groupby("Date")["Estimated Unemployment Rate (%)"]
      .mean()
      .reset_index()
      .sort_values("Date")
)

plt.figure(figsize=(10, 5))
plt.plot(monthly["Date"], monthly["Estimated Unemployment Rate (%)"], marker="o")
plt.title("India Average Unemployment Rate Over Time")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# 4. COVID-19 impact
covid_start = pd.Timestamp("2020-03-01")
before_covid = monthly[monthly["Date"] < covid_start]
during_after_covid = monthly[monthly["Date"] >= covid_start]

before_avg = before_covid["Estimated Unemployment Rate (%)"].mean()
after_avg = during_after_covid["Estimated Unemployment Rate (%)"].mean()

print(f"\nAverage unemployment before March 2020: {before_avg:.2f}%")
print(f"Average unemployment from March 2020 onward: {after_avg:.2f}%")
print(f"Change: {after_avg - before_avg:+.2f} percentage points")

plt.figure(figsize=(10, 5))
plt.plot(before_covid["Date"], before_covid["Estimated Unemployment Rate (%)"], label="Before COVID-19")
plt.plot(during_after_covid["Date"], during_after_covid["Estimated Unemployment Rate (%)"], label="March 2020 onward")
plt.axvline(covid_start, linestyle="--", label="March 2020")
plt.title("Unemployment Rate - COVID-19 Impact")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# 5. Region-wise analysis
region_avg = (
    df.groupby("Region")["Estimated Unemployment Rate (%)"]
      .mean()
      .sort_values(ascending=False)
)

print("\nTop 10 Regions by Average Unemployment Rate:")
print(region_avg.head(10))

plt.figure(figsize=(12, 6))
region_avg.head(10).sort_values().plot(kind="barh")
plt.title("Top 10 Regions by Average Unemployment Rate")
plt.xlabel("Average Unemployment Rate (%)")
plt.tight_layout()
plt.show()

# 6. Rural vs Urban analysis
if "Area" in df.columns:
    area_avg = df.groupby("Area")["Estimated Unemployment Rate (%)"].mean().sort_values(ascending=False)
    print("\nAverage Unemployment Rate by Area:")
    print(area_avg)

    plt.figure(figsize=(7, 5))
    area_avg.plot(kind="bar")
    plt.title("Average Unemployment Rate - Rural vs Urban")
    plt.xlabel("Area")
    plt.ylabel("Unemployment Rate (%)")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()

# 7. Seasonal / month-wise trend
df["Month"] = df["Date"].dt.month
month_avg = df.groupby("Month")["Estimated Unemployment Rate (%)"].mean()

plt.figure(figsize=(8, 5))
plt.plot(month_avg.index, month_avg.values, marker="o")
plt.title("Seasonal Trend - Average Unemployment by Month")
plt.xlabel("Month")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(range(1, 13))
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

print("\nMonth-wise Average Unemployment Rate:")
print(month_avg.round(2))

# 8. Correlation analysis
corr_cols = [c for c in numeric_cols if c in df.columns]
corr = df[corr_cols].corr()

plt.figure(figsize=(7, 5))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="Blues")
plt.title("Correlation Between Unemployment Indicators")
plt.tight_layout()
plt.show()

print("\nAnalysis completed successfully.")
