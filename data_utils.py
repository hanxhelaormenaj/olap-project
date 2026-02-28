import pandas as pd
import streamlit as st

@st.cache_data
def load_data():
    df = pd.read_csv("data/global_retail_sales.csv", parse_dates=["order_date"])
    return df

def dataset_overview(df):
    return {
        "Rows": len(df),
        "Columns": len(df.columns),
        "Years": sorted(df["year"].unique().tolist()),
        "Regions": df["region"].unique().tolist(),
        "Categories": df["category"].unique().tolist()
    }