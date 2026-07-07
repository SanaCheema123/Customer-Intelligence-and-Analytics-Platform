
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW_PATH = ROOT / "data" / "raw" / "customer_transactions.csv"
PROCESSED_PATH = ROOT / "data" / "processed" / "cleaned_customer_data.csv"

def load_data():
    if PROCESSED_PATH.exists():
        return pd.read_csv(PROCESSED_PATH, parse_dates=["InvoiceDate"])
    return pd.read_csv(RAW_PATH, parse_dates=["InvoiceDate"])
