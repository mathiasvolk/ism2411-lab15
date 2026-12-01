#ISM2411 Lab 15 - Aggregate & Chart

''' --- Self-Reflection Questions ---

1) I believe so, yes. The axis are easily readable, the title explains what's being explored, and the data is clear and readable.
2) 
-The South generated $610,185.68 in revenue, 
which was 28.56% above the regional average.

-December generated $200,429.03 in revenue, which was
25.88% above the monthly average.

-The median order size was $145.00, compared to a median of $412.76. 
The right-skewed distribution indicates that the median isa better representation of a typical order.

3)
I honestly think this was one of the easier labs from the more recent modules. I think it helps round off 
the previous 4 labs really well, and gives me a complete understanding of how to produce presentation-ready
insights in a professional fashion. 
'''

#Setup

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

#FINDING:
#The South Generated the most revenue at at $610,185.68.
#This is 28.56% above the regional average.

print("\n--- Question 2 - Which month generated the most revenue?\n")

df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
)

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

#FINDING
#December had the highest revenue at $204,012.67. 
#This was 26.78% above the monthly average.

print("\n --- Question 3: What does the Order Size Distribution Look Like? ---\n")

plt.figure(figsize=(9,5))
plt.hist(df["revenue"], bins=20,
         color="#4682B4", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("charts/q3_distribution,png")
plt.close()

print(
    f"The Median order was: ${df['revenue'].median():,.2f} and"
    f"The Mean order was: ${df['revenue'].mean():,.2f}."
    f"The Distribution was Sekewed right, meaning that the median better represents a typical order."
    f"This is because larger orders tend to skew the mean."
    )

#FINDING
#The Median order was $145.00, and the mean $412.76. 
#Due to the diagram being skewed right, the median better represents a typical order.

print("\n--- Question 4 - Which product category generated the most revenue? ---\n")

by_category = (
    df.groupby("product_category")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

plt.figure(figsize=(9, 5))
sns.barplot(data=by_category, x="product_category", y="revenue", color="#4682B4")
plt.title("Total Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q4_revenue_by_category.png", dpi=150)
plt.close()

top_category = by_category.iloc[0]
category_average = by_category["revenue"].mean()
category_percent = ((top_category["revenue"] - category_average) / category_average) * 100

print(
    f'{top_category["product_category"]} generated the most revenue '
    f'at ${top_category["revenue"]:,.2f}. This is '
    f'{category_percent:.2f}% above the category average.'
)

#FINDING
#Electronics generated the most revenue at $627,982.77, 
#This is 159.24% above the category average.

print("\n---Exercise 6---\n")

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"]
    / region_summary["order_count"]
)

most_orders = region_summary["order_count"].idxmax()
highest_aov = region_summary["average_order_value"].idxmax()

print(f"Region with the most orders: {most_orders}")
print(f"Region with the highest average order value: {highest_aov}")

#FINDING
#The region with the most orders is the South region.
# The region with the highest average order value is the North region.