import matplotlib.pyplot as plt

def perform_eda(df):
    print(df.head())

    plt.hist(df['temperature'])
    plt.title("Temperature Distribution")
    plt.savefig("outputs/graphs/temp_dist.png")
    plt.close()