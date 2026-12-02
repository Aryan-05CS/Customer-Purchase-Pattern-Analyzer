from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "processed" / "customer_transactions_clean.csv"
REPORT_DIR = ROOT / "reports"

def build_analysis(data_file=DATA_FILE):
    df = pd.read_csv(data_file, parse_dates=["Purchase_Date"])
    REPORT_DIR.mkdir(exist_ok=True)

    total_revenue = df["Purchase_Amount"].sum()
    total_orders = df["Transaction_ID"].nunique()
    total_customers = df["Customer_ID"].nunique()
    repeat_customers = (df.groupby("Customer_ID")["Transaction_ID"].nunique() > 1).sum()

    summary = pd.DataFrame([{
        "Total_Revenue": round(total_revenue, 2),
        "Total_Orders": int(total_orders),
        "Total_Customers": int(total_customers),
        "Average_Order_Value": round(total_revenue / total_orders, 2) if total_orders else 0,
        "Revenue_Per_Customer": round(total_revenue / total_customers, 2) if total_customers else 0,
        "Repeat_Purchase_Rate_Pct": round(repeat_customers / total_customers * 100, 2) if total_customers else 0
    }])
    summary.to_csv(REPORT_DIR / "kpi_summary.csv", index=False)

    customer = df.groupby("Customer_ID").agg(
        Total_Spend=("Purchase_Amount", "sum"),
        Purchase_Frequency=("Transaction_ID", "nunique"),
        Average_Order_Value=("Purchase_Amount", "mean"),
        Last_Purchase_Date=("Purchase_Date", "max")
    ).reset_index()
    customer["Customer_Segment"] = "One-time"
    customer.loc[(customer.Purchase_Frequency >= 2) & (customer.Total_Spend >= customer.Total_Spend.quantile(.75)), "Customer_Segment"] = "High-value loyal"
    customer.loc[(customer.Purchase_Frequency >= 2) & (customer.Total_Spend < customer.Total_Spend.quantile(.75)), "Customer_Segment"] = "Repeat"
    customer.loc[(customer.Purchase_Frequency == 1) & (customer.Total_Spend >= customer.Total_Spend.quantile(.75)), "Customer_Segment"] = "High-spend one-time"
    customer.to_csv(REPORT_DIR / "customer_summary.csv", index=False)

    city = df.groupby("City", as_index=False)["Purchase_Amount"].sum().sort_values("Purchase_Amount", ascending=False)
    city.to_csv(REPORT_DIR / "sales_by_city.csv", index=False)

    category = df.groupby("Category", as_index=False)["Purchase_Amount"].sum().sort_values("Purchase_Amount", ascending=False)
    category["Contribution_Pct"] = category["Purchase_Amount"] / total_revenue * 100 if total_revenue else 0
    category.to_csv(REPORT_DIR / "category_performance.csv", index=False)

    payment = df.groupby("Payment_Mode", as_index=False)["Purchase_Amount"].sum().sort_values("Purchase_Amount", ascending=False)
    payment["Share_Pct"] = payment["Purchase_Amount"] / total_revenue * 100 if total_revenue else 0
    payment.to_csv(REPORT_DIR / "payment_mode_share.csv", index=False)

    monthly = df.assign(Month=df["Purchase_Date"].dt.to_period("M").astype(str)).groupby("Month", as_index=False)["Purchase_Amount"].sum()
    monthly.to_csv(REPORT_DIR / "monthly_sales.csv", index=False)

    # RFM: snapshot date is one day after the latest transaction in the dataset.
    snapshot = df["Purchase_Date"].max() + pd.Timedelta(days=1)
    rfm = df.groupby("Customer_ID").agg(
        Recency=("Purchase_Date", lambda x: (snapshot - x.max()).days),
        Frequency=("Transaction_ID", "nunique"),
        Monetary=("Purchase_Amount", "sum")
    ).reset_index()
    # Rank-based scores are robust when many customers share the same values.
    rfm["R_Score"] = pd.qcut(rfm["Recency"].rank(method="first"), 5, labels=[5,4,3,2,1]).astype(int)
    rfm["F_Score"] = pd.qcut(rfm["Frequency"].rank(method="first"), 5, labels=[1,2,3,4,5]).astype(int)
    rfm["M_Score"] = pd.qcut(rfm["Monetary"].rank(method="first"), 5, labels=[1,2,3,4,5]).astype(int)
    rfm["RFM_Score"] = rfm[["R_Score","F_Score","M_Score"]].astype(str).agg("".join, axis=1)
    rfm["Segment"] = "Needs attention"
    # Champions
    rfm.loc[
        (rfm.R_Score >= 4) &
        (rfm.F_Score >= 4) &
        (rfm.M_Score >= 4),
        "Segment"
    ] = "Champions"

    # Loyal Customers
    rfm.loc[
        (rfm.F_Score >= 4) &
        (rfm.M_Score >= 3) &
        (rfm.Segment != "Champions"),
        "Segment"
    ] = "Loyal customers"

    # New Customers
    rfm.loc[
        (rfm.R_Score >= 4) &
        (rfm.F_Score <= 2),
        "Segment"
    ] = "New customers"

    # At Risk
    rfm.loc[
        (rfm.R_Score <= 2) &
        (rfm.F_Score >= 3),
        "Segment"
    ] = "At risk"

    # Potential Loyal Customers
    rfm.loc[
        (rfm.R_Score >= 3) &
        (rfm.F_Score >= 3) &
        (rfm.M_Score >= 3) &
        (rfm.Segment == "Needs attention"),
        "Segment"
    ] = "Potential loyal customers"

    rfm.to_csv(REPORT_DIR / "rfm_segments.csv", index=False)

    print("Analysis complete. CSV reports saved in the reports/ folder.")
    print(summary.to_string(index=False))
    return summary

if __name__ == "__main__":
    build_analysis()
