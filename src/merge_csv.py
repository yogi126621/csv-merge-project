import pandas as pd

file1 = pd.read_csv("data/input/file1.csv")
file2 = pd.read_csv("data/input/file2.csv")

merged = pd.concat([file1, file2])

merged.to_csv("data/output/merged.csv", index=False)

print("CSV files merged successfully!")