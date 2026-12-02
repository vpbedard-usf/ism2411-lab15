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
