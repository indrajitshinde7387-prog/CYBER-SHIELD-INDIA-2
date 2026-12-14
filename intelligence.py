from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "synthetic_cybercrime.csv"

def load_dataset():
    df = pd.read_csv(DATA_PATH)
    df["month"] = pd.to_datetime(df["month"], format="%Y-%m").dt.strftime("%Y-%m")
    return df

def build_kpis(df):
    return {
        "incidents": int(df["incidents"].sum()),
        "states": int(df["state"].nunique()),
        "top_category": str(df.groupby("category")["incidents"].sum().idxmax()),
        "latest_month": str(df["month"].max())
    }
