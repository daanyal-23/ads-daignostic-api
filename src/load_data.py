import pandas as pd

def load_ads_data(path):
    df = pd.read_csv(path)
    df["CTR"] = df["clicks"] / df["impressions"]
    df["CPC"] = df["spend"] / df["clicks"]
    df["ConversionRate"] = df["conversions"] / df["clicks"]
    return df
