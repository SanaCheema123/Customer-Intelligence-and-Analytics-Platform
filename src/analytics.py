
from pathlib import Path
import pandas as pd
from feature_engineering import build_customer_features
from preprocess import clean_data

ROOT = Path(__file__).resolve().parents[1]
PROCESSED_PATH = ROOT / "data" / "processed" / "cleaned_customer_data.csv"
CUSTOMER_FEATURES_PATH = ROOT / "data" / "processed" / "customer_features.csv"

def get_data():
    if not PROCESSED_PATH.exists():
        clean_data()
    if not CUSTOMER_FEATURES_PATH.exists():
        build_customer_features()
    df = pd.read_csv(PROCESSED_PATH, parse_dates=["InvoiceDate"])
    customers = pd.read_csv(CUSTOMER_FEATURES_PATH, parse_dates=["FirstPurchase", "LastPurchase"])
    return df, customers

def kpis(df):
    return {
        "total_revenue": round(df["Revenue"].sum(), 2),
        "total_customers": df["CustomerID"].nunique(),
        "total_orders": df["InvoiceNo"].nunique(),
        "avg_order_value": round(df["Revenue"].sum() / max(df["InvoiceNo"].nunique(), 1), 2),
        "total_products": df["Product"].nunique()
    }

def business_insights(df, customers):
    top_country = df.groupby("Country")["Revenue"].sum().idxmax()
    top_product = df.groupby("Product")["Revenue"].sum().idxmax()
    top_customer = customers.sort_values("TotalRevenue", ascending=False).iloc[0]["CustomerID"]
    best_month = df.groupby("MonthName")["Revenue"].sum().idxmax()

    return [
        f"Top revenue country is {top_country}.",
        f"Best performing product by revenue is {top_product}.",
        f"Highest value customer is {top_customer}.",
        f"Peak sales month is {best_month}.",
        f"Average order value is {round(df['Revenue'].sum() / max(df['InvoiceNo'].nunique(), 1), 2)}."
    ]
