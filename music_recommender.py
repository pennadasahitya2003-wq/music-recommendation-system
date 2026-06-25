import pandas as pd

d = pd.read_csv("songs.csv")

g = input("Enter genre: ")

r = d[d["Genre"].str.lower() == g.lower()]

if len(r) > 0:
    print("\nRecommended Songs:")
    print(r[["Song", "Artist"]])
else:
    print("No songs found.")