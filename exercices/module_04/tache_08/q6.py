import pandas as pd

df = pd.read_csv("basket.csv")

resultat = df.groupby(["Team", "country"])["Player"].count()

print(resultat)