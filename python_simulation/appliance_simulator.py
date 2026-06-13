import pandas as pd
from datetime import datetime

appliances = {
    "Fan": 75,
    "LED TV": 120,
    "Refrigerator": 300,
    "Washing Machine": 500,
    "Air Conditioner": 1800
}

voltage = 230

print("\nAvailable Appliances")

for i, item in enumerate(appliances.keys(), start=1):
    print(f"{i}. {item}")

choice = int(input("\nSelect Appliance: "))

selected = list(appliances.keys())[choice-1]

power = appliances[selected]

current = round(power / voltage, 2)

energy = power / 1000

cost = energy * 8

alert = "NORMAL"

if power > 1500:
    alert = "HIGH CONSUMPTION"

data = {
    "Timestamp":[datetime.now()],
    "Voltage":[voltage],
    "Current":[current],
    "Power":[power],
    "Energy_kWh":[energy],
    "Cost":[cost],
    "Alert":[alert]
}

df = pd.DataFrame(data)

df.to_csv(
    "data/energy_data.csv",
    mode="a",
    header=False,
    index=False
)

print(f"\n{selected} Data Saved")