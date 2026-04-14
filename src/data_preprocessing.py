# src/data_preprocessing.py

import pandas as pd

# 🔹 Load data
def load_data(path):
    df = pd.read_csv(path)
    print("✅ Data loaded")
    return df

# 🔹 Clean data
def clean_data(df):
    df = df.dropna()
    df.columns = df.columns.str.strip().str.lower()
    print("✅ Data cleaned")
    return df

# 🔹 Split data
def split_data(df):
    print("Columns:", df.columns)

    if "label" not in df.columns:
        raise Exception("❌ label column missing")

    X = df.drop("label", axis=1)
    y = df["label"]
    return X, y