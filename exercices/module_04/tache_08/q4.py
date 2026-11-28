import pandas as pd

df = pd.read_csv("basket.csv")

top_sal = df.nlargest(10, "salary")

print(top_sal[["Team", "salary"]])