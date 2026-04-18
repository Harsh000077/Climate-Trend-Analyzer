def trend_analysis(df):
    yearly = df.groupby('year')['temperature'].mean()
    print(yearly)