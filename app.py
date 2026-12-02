
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------
st.set_page_config(
    page_title="Customer Purchase Pattern Analyzer",
    page_icon="📊",
    layout="wide"
)

# -------------------------------
# PROJECT PATHS
# -------------------------------
ROOT = Path(__file__).resolve().parent
REPORTS = ROOT / "reports"

# -------------------------------
# LOAD DATA
# -------------------------------
@st.cache_data
def load_data():

    files = {
        "kpi": "kpi_summary.csv",
        "customers": "customer_summary.csv",
        "city": "sales_by_city.csv",
        "category": "category_performance.csv",
        "payment": "payment_mode_share.csv",
        "monthly": "monthly_sales.csv",
        "rfm": "rfm_segments.csv"
    }

    data = {}

    for key, filename in files.items():
        path = REPORTS / filename
        data[key] = pd.read_csv(path)

    return data


data = load_data()

# -------------------------------
# HEADER
# -------------------------------
st.title("📊 Customer Purchase Pattern Analyzer")

st.markdown(
    "Interactive business intelligence dashboard "
    "for customer behavior and sales analysis."
)

st.divider()

# -------------------------------
# INTERACTIVE DASHBOARD FILTERS
# -------------------------------
st.subheader("🔎 Dashboard Filters")

filter_col1, filter_col2, filter_col3 = st.columns(3)

# City filter
city_options = ["All Cities"] + sorted(
    data["city"]["City"].dropna().unique().tolist()
)

with filter_col1:
    selected_city = st.selectbox(
        "Select City",
        city_options
    )

# Category filter
category_options = ["All Categories"] + sorted(
    data["category"]["Category"].dropna().unique().tolist()
)

with filter_col2:
    selected_category = st.selectbox(
        "Select Product Category",
        category_options
    )

# Customer segment filter
segment_options = ["All Segments"] + sorted(
    data["customers"]["Customer_Segment"].dropna().unique().tolist()
)

with filter_col3:
    selected_customer_segment = st.selectbox(
        "Select Customer Segment",
        segment_options
    )

# -------------------------------
# APPLY FILTERS
# -------------------------------
city_filtered = data["city"].copy()
category_filtered = data["category"].copy()
customers_filtered = data["customers"].copy()

if selected_city != "All Cities":
    city_filtered = city_filtered[
        city_filtered["City"] == selected_city
    ]

if selected_category != "All Categories":
    category_filtered = category_filtered[
        category_filtered["Category"] == selected_category
    ]

if selected_customer_segment != "All Segments":
    customers_filtered = customers_filtered[
        customers_filtered["Customer_Segment"]
        == selected_customer_segment
    ]

st.caption(
    "City, category and customer segment filters apply "
    "to their respective analysis sections. "
    "Other charts display overall results."
)

st.divider()

# -------------------------------
# KPI METRICS
# -------------------------------
st.subheader("📌 Overall Business Performance")

kpi = data["kpi"].iloc[0]

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"₹{kpi['Total_Revenue']:,.2f}"
)

col2.metric(
    "Total Orders",
    f"{int(kpi['Total_Orders']):,}"
)

col3.metric(
    "Total Customers",
    f"{int(kpi['Total_Customers']):,}"
)

col4.metric(
    "Average Order Value",
    f"₹{kpi['Average_Order_Value']:,.2f}"
)

# -------------------------------
# MONTHLY SALES TREND
# -------------------------------
st.divider()

st.subheader("📈 Monthly Revenue Trend")

monthly = data["monthly"]

fig_monthly = px.line(
    monthly,
    x="Month",
    y="Purchase_Amount",
    markers=True,
    title="Monthly Revenue"
)

fig_monthly.update_layout(
    xaxis_title="Month",
    yaxis_title="Revenue (₹)",
    template="plotly_white"
)

st.plotly_chart(
    fig_monthly,
    use_container_width=True
)

# -------------------------------
# CATEGORY PERFORMANCE
# -------------------------------
st.divider()

st.subheader("🛍️ Category Performance")

if not category_filtered.empty:

    fig_category = px.bar(
        category_filtered,
        x="Category",
        y="Purchase_Amount",
        color="Category",
        text_auto=".2s",
        title="Revenue by Category"
    )

    fig_category.update_layout(
        template="plotly_white",
        yaxis_title="Revenue (₹)"
    )

    st.plotly_chart(
        fig_category,
        use_container_width=True
    )

else:
    st.info("No category data available for this selection.")

# -------------------------------
# CITY ANALYSIS
# -------------------------------
st.divider()

st.subheader("🌍 City-wise Sales")

if not city_filtered.empty:

    city_chart_data = city_filtered.sort_values(
        by="Purchase_Amount",
        ascending=False
    ).head(10)

    fig_city = px.bar(
        city_chart_data,
        x="City",
        y="Purchase_Amount",
        color="Purchase_Amount",
        text_auto=".2s",
        title="Top Cities by Revenue"
    )

    fig_city.update_layout(
        template="plotly_white",
        yaxis_title="Revenue (₹)"
    )

    st.plotly_chart(
        fig_city,
        use_container_width=True
    )

else:
    st.info("No city data available for this selection.")

# -------------------------------
# PAYMENT ANALYSIS
# -------------------------------
st.divider()

st.subheader("💳 Payment Mode Analysis")

payment = data["payment"]

fig_payment = px.pie(
    payment,
    names="Payment_Mode",
    values="Purchase_Amount",
    hole=0.45,
    title="Revenue Distribution by Payment Mode"
)

st.plotly_chart(
    fig_payment,
    use_container_width=True
)

# -------------------------------
# CUSTOMER SEGMENT ANALYSIS
# -------------------------------
st.divider()

st.subheader("👥 Customer Segmentation")

if not customers_filtered.empty:

    segment_counts = (
        customers_filtered["Customer_Segment"]
        .value_counts()
        .reset_index()
    )

    segment_counts.columns = [
        "Customer_Segment",
        "Customer_Count"
    ]

    fig_segment = px.pie(
        segment_counts,
        names="Customer_Segment",
        values="Customer_Count",
        hole=0.45,
        title="Customer Distribution by Segment"
    )

    st.plotly_chart(
        fig_segment,
        use_container_width=True
    )

else:
    st.info("No customer data available for this selection.")

# -------------------------------
# RFM ANALYSIS
# -------------------------------
st.divider()

st.subheader("🎯 RFM Customer Segmentation")

rfm = data["rfm"]

rfm_counts = (
    rfm["Segment"]
    .value_counts()
    .reset_index()
)

rfm_counts.columns = [
    "Segment",
    "Customer_Count"
]

fig_rfm = px.bar(
    rfm_counts,
    x="Segment",
    y="Customer_Count",
    color="Segment",
    text="Customer_Count",
    title="Customer Distribution Across RFM Segments"
)

fig_rfm.update_layout(
    template="plotly_white",
    xaxis_title="Customer Segment",
    yaxis_title="Number of Customers"
)

st.plotly_chart(
    fig_rfm,
    use_container_width=True
)

# -------------------------------
# CUSTOMER DATA TABLE
# -------------------------------
st.divider()

st.subheader("📋 Customer Details")

st.caption(
    f"Showing {len(customers_filtered)} customers "
    "based on the selected customer segment."
)

if not customers_filtered.empty:

    st.dataframe(
        customers_filtered.sort_values(
            by="Total_Spend",
            ascending=False
        ),
        use_container_width=True
    )

else:
    st.info("No customers found for this selection.")

# -------------------------------
# BUSINESS INSIGHTS & RECOMMENDATIONS
# -------------------------------
st.divider()

st.header("💡 Business Insights & Recommendations")

st.write(
    "Explore business findings and actionable recommendations "
    "generated from customer purchase analysis."
)

report_path = ROOT / "reports" / "business_insights_report.md"

try:

    with open(report_path, "r", encoding="utf-8") as file:
        report_content = file.read()

    with st.expander(
        "📊 View Complete Business Insights Report",
        expanded=True
    ):
        st.markdown(report_content)

    st.success(
        "Business insights report loaded successfully!"
    )

except FileNotFoundError:

    st.warning(
        "Business insights report not found. "
        "Please run business_insights.py first."
    )

# -------------------------------
# FOOTER
# -------------------------------
st.divider()

st.success(
    "Dashboard loaded successfully!"
)

st.caption(
    "Customer Purchase Pattern Analyzer | "
    "Python | Pandas | Plotly | Streamlit"
)
