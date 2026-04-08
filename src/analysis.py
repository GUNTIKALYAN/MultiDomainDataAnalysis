import pandas as pd


def basic_stats(df, col):
    return {
        "mean": df[col].mean(),
        "median": df[col].median(),
        "std": df[col].std()
    }


def group_sum(df, group_col, value_col):
    return df.groupby(group_col)[value_col].sum().sort_values(ascending=False)


def correlation(df, cols):
    return df[cols].corr()


# Finance Analysis

def add_finance_features(df, short=7, long=30):
    df = df.copy()

    df['Daily_Return'] = df['Close'].pct_change()
    df['MA_short'] = df['Close'].rolling(short).mean()
    df['MA_long'] = df['Close'].rolling(long).mean()

    df['Volatility'] = df['Daily_Return'].rolling(short).std()

    df['Trend'] = df['MA_short'] > df['MA_long']
    df['Trend'] = df['Trend'].map({True: 'Uptrend', False: 'Downtrend'})

    return df


def cumulative_returns(df):
    df['Cumulative_Return'] = (1 + df['Daily_Return']).cumprod()
    return df