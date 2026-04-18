from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.eda import perform_eda
from src.trend_analysis import trend_analysis
from src.anomaly_detection import detect_anomalies
from src.visualization import plot_trends

def main():
    df = load_data("data/climate_data.csv")
    df = preprocess_data(df)

    perform_eda(df)
    trend_analysis(df)

    anomalies = detect_anomalies(df)

    plot_trends(df, anomalies)

if __name__ == "__main__":
    main()