import pandas as pd

def preprocess_data(df):
    df['date'] = pd.to_datetime(df['date'])
    df = df.dropna()
    df['year'] = df['date'].dt.year
    return df