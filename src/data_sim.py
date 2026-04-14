import pandas as pd
import numpy as np
import os

os.makedirs("data/raw", exist_ok=True)

np.random.seed(42)
n = 1000

df = pd.DataFrame({
    "temperature": np.random.normal(60, 12, n),
    "vibration": np.random.normal(3, 1.2, n),
    "current": np.random.normal(10, 2, n)
})

df["failure"] = (
    (df["temperature"] > 78) |
    (df["vibration"] > 5) |
    (df["current"] > 14)
).astype(int)

df.to_csv("data/raw/iot_sensor_data.csv", index=False)

print("Dataset created:", df.shape)