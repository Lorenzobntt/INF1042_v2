import pandas as pd

df = pd.read_csv("basket.csv")

resultat = df.groupby("position")["salary"].agg(["mean", "max", "min"])

print(resultat)