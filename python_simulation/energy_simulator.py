import pandas as pd
import random
from datetime import datetime

VOLTAGE = 230

current = round(random.uniform(0.5, 10), 2)

power = VOLTAGE * current

energy = power / 1000

cost = energy * 8

alert = "NORMAL"

if power > 1500:
    alert = "HIGH CONSUMPTION"

data = {
    "Timestamp": [datetime.now()],
    "Voltage": [VOLTAGE],
    "Current": [current],
    "Power": [power],
    "Energy_kWh": [energy],
    "Cost": [cost],
    "Alert": [alert]
}

df = pd.DataFrame(data)

df.to_csv(
    "data/energy_data.csv",
    mode="a",
    header=False,
    index=False
)

print(df)