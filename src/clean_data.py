from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "customer_transactions.csv"
CLEAN_FILE = ROOT / "data" / "processed" / "customer_transactions_clean.csv"

def clean_transactions(input_file=RAW_FILE, output_file=CLEAN_FILE):
    df = pd.read_csv(input_file)
    df.columns = [c.strip() for c in df.columns]

    required = ["Transaction_ID", "Customer_ID", "Purchase_Date", "Product",
                "Category", "Quantity", "Unit_Price", "Purchase_Amount",
                "Payment_Mode", "City"]
    missing_cols = [c for c in required if c not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")

    starting_rows = len(df)
    df = df.drop_duplicates(subset=["Transaction_ID"], keep="first").copy()

    df["Purchase_Date"] = pd.to_datetime(df["Purchase_Date"], errors="coerce")
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["Unit_Price"] = pd.to_numeric(df["Unit_Price"], errors="coerce")
    df["Purchase_Amount"] = pd.to_numeric(df["Purchase_Amount"], errors="coerce")

    # Recalculate missing amounts when quantity and unit price are available.
    calculated = df["Quantity"] * df["Unit_Price"]
    df["Purchase_Amount"] = df["Purchase_Amount"].fillna(calculated)

    # Drop rows that cannot be used reliably in sales analysis.
    df = df.dropna(subset=["Transaction_ID", "Customer_ID", "Purchase_Date",
                           "Quantity", "Unit_Price", "Purchase_Amount"])
    df = df[(df["Quantity"] > 0) & (df["Unit_Price"] >= 0) &
            (df["Purchase_Amount"] >= 0)].copy()

    for col in ["Product", "Category", "Payment_Mode", "City"]:
        df[col] = df[col].fillna("Unknown").astype(str).str.strip()
        df[col] = df[col].replace("", "Unknown")

    df["Customer_ID"] = df["Customer_ID"].astype(str).str.strip().str.upper()
    df["Transaction_ID"] = df["Transaction_ID"].astype(str).str.strip().str.upper()
    df["Purchase_Amount"] = df["Purchase_Amount"].round(2)
    df["Purchase_Date"] = df["Purchase_Date"].dt.strftime("%Y-%m-%d")

    output_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False)

    print(f"Rows before cleaning: {starting_rows}")
    print(f"Rows after cleaning:  {len(df)}")
    print(f"Duplicate transaction IDs removed: {starting_rows - len(df)}")
    print(f"Saved cleaned data to: {output_file}")
    return df

if __name__ == "__main__":
    clean_transactions()
