from sklearn.ensemble import RandomForestClassifier

def train_model(df):
    df["underperforming"] = (df["conversions"] < 5).astype(int)
    X = df[["CTR", "CPC", "ConversionRate"]]
    y = df["underperforming"]

    model = RandomForestClassifier()
    model.fit(X, y)
    return model
