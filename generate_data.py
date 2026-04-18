import pandas as pd
import numpy as np
import os

os.makedirs("data", exist_ok=True)

dates = pd.date_range(start="2010-01-01", periods=3650)

data = pd.DataFrame({
    "date": dates,
    "temperature": 20 + np.sin(np.arange(3650)/365)*10 + np.random.randn(3650),
    "rainfall": np.random.randint(0, 100, 3650)
})

data.to_csv("data/climate_data.csv", index=False)

print("Dataset created successfully!")