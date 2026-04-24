import pandas as pd
df = pd.read_csv("iris.csv")
df["petal_area"] = df["petal_length"] * df["petal_width"]
df.to_csv("iris_processed.csv", index=False)
