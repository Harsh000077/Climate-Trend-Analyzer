import matplotlib.pyplot as plt

def plot_trends(df, anomalies):
    plt.plot(df['date'], df['temperature'])

    plt.scatter(anomalies['date'], anomalies['temperature'], color='red')

    plt.title("Temperature Trend with Anomalies")
    plt.savefig("outputs/graphs/trend.png")
    plt.close()