
from pathlib import Path
from datetime import datetime
import pandas as pd

# Project paths
ROOT = Path(__file__).resolve().parent
REPORTS = ROOT / "reports"

# Load existing analysis reports
kpi = pd.read_csv(REPORTS / "kpi_summary.csv")
category = pd.read_csv(REPORTS / "category_performance.csv")
city = pd.read_csv(REPORTS / "sales_by_city.csv")
rfm = pd.read_csv(REPORTS / "rfm_segments.csv")

# Read KPI values
k = kpi.iloc[0]

total_revenue = float(k["Total_Revenue"])
total_orders = int(k["Total_Orders"])
total_customers = int(k["Total_Customers"])
average_order_value = float(k["Average_Order_Value"])
repeat_rate = float(k["Repeat_Purchase_Rate_Pct"])

# Sort category performance
category = category.sort_values(
    "Purchase_Amount", ascending=False
)

top_category = category.iloc[0]
lowest_category = category.iloc[-1]

top_two_share = category.head(2)["Contribution_Pct"].sum()

# Sort city performance and exclude Unknown
city = city[
    city["City"].astype(str).str.lower() != "unknown"
]
city = city.sort_values("Purchase_Amount", ascending=False)

top_city = city.iloc[0]
top_five_cities = city.head(5)

# Calculate RFM segment distribution
segment_counts = rfm["Segment"].value_counts()
segment_percentages = (
    segment_counts / len(rfm) * 100
)

needs_attention = int(
    segment_counts.get("Needs attention", 0)
)
champions = int(segment_counts.get("Champions", 0))
new_customers = int(segment_counts.get("New customers", 0))
at_risk = int(segment_counts.get("At risk", 0))

# Build business insights
insights = []

insights.append(
    f"Electronics is the highest-revenue category, "
    f"generating ₹{top_category['Purchase_Amount']:,.2f} "
    f"({top_category['Contribution_Pct']:.2f}% of revenue)."
)

insights.append(
    f"The top two categories contribute "
    f"{top_two_share:.2f}% of total category revenue."
)

insights.append(
    f"{top_city['City']} is the highest-revenue city, "
    f"with sales of ₹{top_city['Purchase_Amount']:,.2f}."
)

insights.append(
    f"{needs_attention} customers "
    f"({needs_attention / total_customers * 100:.2f}%) "
    f"are classified as Needs attention in the RFM analysis."
)

# Create recommendations
recommendations = [
    (
        "Category strategy",
        f"Prioritize inventory planning and targeted promotions "
        f"for {top_category['Category']}, while testing campaigns "
        f"to improve sales in {lowest_category['Category']}."
    ),
    (
        "Customer retention",
        f"Review the {needs_attention} customers in the "
        f"Needs attention segment. Consider personalized "
        f"win-back campaigns and monitor their response."
    ),
    (
        "Customer loyalty",
        f"Develop loyalty rewards and early-access offers "
        f"for the {champions} Champions customers."
    ),
    (
        "New customer engagement",
        f"Create welcome offers and follow-up communication "
        f"for the {new_customers} New customers."
    ),
    (
        "City-level marketing",
        f"Evaluate targeted campaigns in {top_city['City']} "
        f"and compare their results with other high-revenue cities."
    ),
]

# Generate Markdown report
lines = [
    "# Customer Purchase Pattern Analyzer",
    "## Business Insights & Recommendations",
    "",
    f"Report generated: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
    "",
    "## 1. Business Performance",
    "",
    f"- Total Revenue: ₹{total_revenue:,.2f}",
    f"- Total Orders: {total_orders:,}",
    f"- Total Customers: {total_customers:,}",
    f"- Average Order Value: ₹{average_order_value:,.2f}",
    f"- Repeat Purchase Rate: {repeat_rate:.2f}%",
    "",
    "## 2. Key Business Insights",
    "",
]

for i, insight in enumerate(insights, start=1):
    lines.append(f"{i}. {insight}")

lines += [
    "",
    "## 3. Category Performance",
    "",
    "| Category | Revenue | Contribution |",
    "|---|---:|---:|",
]

for _, row in category.iterrows():
    lines.append(
        f"| {row['Category']} | "
        f"₹{row['Purchase_Amount']:,.2f} | "
        f"{row['Contribution_Pct']:.2f}% |"
    )

lines += [
    "",
    "## 4. Top Five Cities",
    "",
    "| City | Revenue |",
    "|---|---:|",
]

for _, row in top_five_cities.iterrows():
    lines.append(
        f"| {row['City']} | ₹{row['Purchase_Amount']:,.2f} |"
    )

lines += [
    "",
    "## 5. RFM Customer Segments",
    "",
    "| Segment | Customers | Share |",
    "|---|---:|---:|",
]

for segment, count in segment_counts.items():
    percentage = segment_percentages[segment]
    lines.append(
        f"| {segment} | {count} | {percentage:.2f}% |"
    )

lines += [
    "",
    "## 6. Business Recommendations",
    "",
]

for i, (heading, recommendation) in enumerate(
    recommendations, start=1
):
    lines.append(f"### {i}. {heading}")
    lines.append(recommendation)
    lines.append("")

lines += [
    "## 7. Conclusion",
    "",
    "The analysis identifies category concentration, "
    "high-performing cities, repeat purchasing behavior, "
    "and customer retention opportunities. "
    "The business can use these findings to guide "
    "marketing, inventory, and customer engagement decisions.",
    "",
    "---",
    "*This report is generated from the project's existing "
    "analysis CSV files. Recommendations are suggestions "
    "based on the available dataset.*",
]

# Save the report
output_file = REPORTS / "business_insights_report.md"
output_file.write_text("\n".join(lines), encoding="utf-8")

print("\nBusiness insights report generated successfully!")
print(f"Report location: {output_file}")
print(f"Customers needing attention: {needs_attention}")
print(f"Champions customers: {champions}")
