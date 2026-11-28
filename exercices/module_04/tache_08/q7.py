import pandas as pd

df = pd.read_csv("basket.csv")

df["total_points"] = df["ppg"] * df["games played"]
df["points_per_dollar"] = df["total_points"] / df["salary"]

resultat = df.nsmallest(5, "points_per_dollar")

print(resultat[["Player", "points_per_dollar"]])