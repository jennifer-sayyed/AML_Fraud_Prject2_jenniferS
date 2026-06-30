import pandas as pd

sanctions_df = pd.read_csv("data/sanctions_list.csv")

def is_sanctioned(name: str):
    return name.lower() in sanctions_df["name"].str.lower().values