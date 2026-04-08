import os
import pandas as pd


def load_data(path):
    return pd.read_csv(path)


def save_csv(df, path):
    df.to_csv(path, index=False)


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def print_shape(df):
    print(f"Shape: {df.shape}")


def missing_summary(df):
    missing = df.isnull().sum()
    percent = (missing / len(df)) * 100
    return pd.DataFrame({"Missing": missing, "Percent": percent})