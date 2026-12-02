#1. 
#2. 
#3. 

from zipfile import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

df = pd.read_csv("data/clean_sales.csv")

print("exercise 1")
region = df.groupby("region")["revenue"].sum().sort_values(ascending=False).reset_index()
output = Path("charts/q1_revenue_by_region.png")
output.parent.mkdir(parents=True, exist_ok=True)
plt.figure(figsize=(10, 6))
bars = plt.bar(region["region"], region["revenue"], color=sns.color_palette("pastel"))
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.savefig(output)
plt.close()
print(region.head())
print("The top region is South. The dollar amount is $610,185.68")

print("exercise 2")

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df['month'] = df['order_date'].dt.month
monthly = (df.dropna(subset=["month"]).groupby("month", as_index=False)["revenue"].sum().sort_values(by="month", ascending=True))
monthly["month"] = monthly["month"].astype(int)
output = Path("charts/q2_monthly_trend.png")
output.parent.mkdir(parents=True, exist_ok=True)
plt.figure(figsize=(10, 6))
plt.plot(monthly["month"], monthly["revenue"], marker='o', color='b')
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(monthly["month"])
plt.grid()
plt.savefig(output)
plt.close()

print(monthly.head(12))
print("The month with the highest revenue is December. The dollar amount is $200,429.03")

print("exercise 3")

df = pd.read_csv("data/clean_sales.csv")
output_path = Path("charts/q3_order_distribution.png")
output_path.parent.mkdir(parents=True, exist_ok=True)
plt.figure(figsize=(10, 6))
plt.hist(df["revenue"], bins=20, color='skyblue', edgecolor='black')
plt.title("Distribution of Order Revenue", fontsize=14, fontweight="bold", pad=12)
plt.xlabel("Revenue", fontsize=12, labelpad=10)
plt.ylabel("Frequency", fontsize=12, labelpad=10)
plt.grid(axis='y', alpha=0.75)
plt.legend(["Revenue Distribution"], loc="upper right", fontsize=10)
plt.savefig(output_path)
plt.close()

mean = df["revenue"].mean()
median = df["revenue"].median()
print(f"Mean revenue: ${mean:.2f}")
print(f"Median revenue: ${median:.2f}")

print("The distribuiton is right-skewed. The mean is higher than the median, indicating that there are some high-revenue orders that are pulling the average up.")

