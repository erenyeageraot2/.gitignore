import os

import fastf1
import matplotlib.pyplot as plt

# Save downloads locally so later runs are faster
os.makedirs("cache", exist_ok=True)
fastf1.Cache.enable_cache("cache")

# Load one dry race: 2024 Bahrain Grand Prix
session = fastf1.get_session(2024, "Bahrain", "R")
session.load(telemetry=False, weather=False, messages=False)

# Drop pit in/out laps, non-green laps (e.g. safety car) and lap 1
laps = session.laps.pick_wo_box().pick_track_status("1")
laps = laps[laps["LapNumber"] > 1]

columns = ["Driver", "Compound", "TyreLife", "LapNumber", "LapTime"]
data = laps[columns].dropna().copy()
data["LapSeconds"] = data["LapTime"].dt.total_seconds()
data.drop(columns="LapTime").to_csv("laps.csv", index=False)

print(data.head())
print(data["Compound"].value_counts())

# Average lap time at each tyre age, per compound
average = data.groupby(["Compound", "TyreLife"])["LapSeconds"].mean()
average.unstack("Compound").plot()
plt.xlabel("Tyre age (laps)")
plt.ylabel("Average lap time (s)")
plt.title("2024 Bahrain GP: raw tyre trend")
plt.savefig("tyre_trend.png", dpi=150)
plt.show()