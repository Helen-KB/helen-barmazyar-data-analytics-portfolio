"""Download the original UCI file and convert it to a CSV without cleaning."""
from pathlib import Path
from urllib.request import urlretrieve
import zipfile
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
URL = "https://archive.ics.uci.edu/static/public/352/online+retail.zip"
DATA.mkdir(exist_ok=True)
archive = DATA / "online-retail.zip"
xlsx = DATA / "Online Retail.xlsx"
csv = DATA / "UCI_Online_Retail.csv"

if not csv.exists():
    urlretrieve(URL, archive)
    with zipfile.ZipFile(archive) as source:
        with source.open("Online Retail.xlsx") as f, xlsx.open("wb") as target:
            target.write(f.read())
    df = pd.read_excel(xlsx, dtype={
        "InvoiceNo": str, "StockCode": str, "CustomerID": "Int64"
    })
    if df.shape != (541909, 8):
        raise ValueError(f"Unexpected source shape: {df.shape}")
    df.to_csv(csv, index=False, date_format="%Y-%m-%d %H:%M:%S")
    print(f"Saved {len(df):,} source records to {csv}")
else:
    print(f"CSV already exists: {csv}")
