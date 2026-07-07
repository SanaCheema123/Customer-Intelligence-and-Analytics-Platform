
from pathlib import Path
import pandas as pd
from preprocess import clean_data

ROOT = Path(__file__).resolve().parents[1]
PROCESSED_PATH = ROOT / "data" / "processed" / "cleaned_customer_data.csv"
CUSTOMER_FEATURES_PATH = ROOT / "data" / "processed" / "customer_features.csv"

def build_customer_features():
    if not PROCESSED_PATH.exists():
        df = clean_data()
    else:
        df = pd.read_csv(PROCESSED_PATH, parse_dates=["InvoiceDate"])

    latest_date = df["InvoiceDate"].max()

    customer = df.groupby("CustomerID").agg(
        TotalRevenue=("Revenue", "sum"),
        TotalOrders=("InvoiceNo", "nunique"),
        TotalQuantity=("Quantity", "sum"),
        FirstPurchase=("InvoiceDate", "min"),
        LastPurchase=("InvoiceDate", "max"),
        Country=("Country", lambda x: x.mode().iloc[0])
    ).reset_index()

    customer["AverageOrderValue"] = (customer["TotalRevenue"] / customer["TotalOrders"]).round(2)
    customer["RecencyDays"] = (latest_date - customer["LastPurchase"]).dt.days
    customer["CustomerLifetimeDays"] = (customer["LastPurchase"] - customer["FirstPurchase"]).dt.days + 1
    customer["PurchaseFrequency"] = (customer["TotalOrders"] / customer["CustomerLifetimeDays"]).round(3)

    def segment(row):
        if row["TotalRevenue"] >= customer["TotalRevenue"].quantile(0.75):
            return "High Value"
        if row["TotalOrders"] >= customer["TotalOrders"].quantile(0.75):
            return "Loyal"
        if row["RecencyDays"] <= customer["RecencyDays"].quantile(0.25):
            return "Recent"
        return "Standard"

    customer["CustomerSegment"] = customer.apply(segment, axis=1)
    CUSTOMER_FEATURES_PATH.parent.mkdir(parents=True, exist_ok=True)
    customer.to_csv(CUSTOMER_FEATURES_PATH, index=False)
    print(f"Customer features saved: {CUSTOMER_FEATURES_PATH}")
    return customer

if __name__ == "__main__":
    build_customer_features()
