import pandas as pd
import numpy as np


def clean_basic(df):
    df = df.copy()

    # Standardize columns
    df.columns = df.columns.str.strip().str.replace(" ", "_")

    return df


def fill_missing(df):
    df = df.copy()

    num_cols = df.select_dtypes(include=np.number).columns
    cat_cols = df.select_dtypes(include='object').columns

    for col in num_cols:
        df[col].fillna(df[col].median(), inplace=True)

    for col in cat_cols:
        df[col].fillna(df[col].mode()[0], inplace=True)

    return df


def handle_outliers_iqr(df, col):
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    df[col] = df[col].clip(lower, upper)
    return df


#  Finance Specific  

def clean_finance(df):
    df.columns = ['Date', 'Close', 'High', 'Low', 'Open', 'Volume']
    df = df.iloc[2:].reset_index(drop=True)

    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

    cols = ['Close', 'High', 'Low', 'Open', 'Volume']
    for col in cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    df = df.dropna().sort_values(by='Date').reset_index(drop=True)

    return df