#ISM2411 Lab 15 - Aggregate & Chart

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import calendar

#Load Cleaned Data
df = pd.read_csv("data/clean_sales.csv")

#Convert order_date to datetime format
df["order_date"] = pd.to_datetime(df["order_date"])

#Display First five rows & Info
print(df.head())
print(df.info())

print("---Question 1 - Which Region Drives the most revenue? ---\n")

#Calculate total Revenue for each Region
by_region = df.groupby("region")["revenue"].sum().reset_index()

#Sort from highest to lowest
by_region = by_region.sort_values("revenue", ascending = False)

#Create Figure

plt.figure(figsize=(9, 5))

sns.barplot(data=by_region, x="region", y="revenue", color="#4682B4")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

#Calculations

top_region = by_region.iloc[0]
region_average = by_region["revenue"].mean()

region_percent = ((top_region["revenue"] - region_average) / region_average) * 100

#Statement

print(f'{top_region["region"]} generated the most revenue '
      f'at ${top_region["revenue"]:,.2f}, This is '
      f'{region_percent:.2f}% above the regional average.')

#Exercise 5: Seaborn Version

#Seaborn provides an easier, faster, and cleaner way to handle matplotlib which applies styling automatically.

print("\n--- Question 2 - Which month generated the most revenue?\n")

df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
)

# Create Figure
plt.figure(figsize=(10, 5))
plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    color="#4682B4",
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13), list(calendar.month_abbr)[1:])
plt.tight_layout()
plt.savefig("charts/q2_monthly.png", dpi=150)
plt.close()

peak_month = int(monthly_revenue.idxmax())
peak_revenue = monthly_revenue.max()
monthly_average = monthly_revenue.mean()

percent_above = ((peak_revenue - monthly_average) / monthly_average) * 100

print(
    f"{calendar.month_name[peak_month]} had the highest "
    f"revenue at ${peak_revenue:,.2f}.  This was "
    f"{percent_above:.2f}% above the monthly average."
)

