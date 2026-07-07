
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw" / "customer_transactions.csv"
PROCESSED_PATH = ROOT / "data" / "processed" / "cleaned_customer_data.csv"

def clean_data():
    df = pd.read_csv(RAW_PATH)
    df.columns = [c.strip() for c in df.columns]

    df = df.drop_duplicates()
    df = df.dropna(subset=["CustomerID"])
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")
    df = df.dropna(subset=["Quantity", "UnitPrice", "InvoiceDate"])
    df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    df["Year"] = df["InvoiceDate"].dt.year
    df["Month"] = df["InvoiceDate"].dt.month
    df["MonthName"] = df["InvoiceDate"].dt.strftime("%b")
    df["Day"] = df["InvoiceDate"].dt.day
    df["Weekday"] = df["InvoiceDate"].dt.day_name()
    df["Hour"] = df["InvoiceDate"].dt.hour

    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False)
    print(f"Cleaned data saved: {PROCESSED_PATH}")
    print(f"Rows after cleaning: {len(df)}")
    return df

if __name__ == "__main__":
    clean_data()
