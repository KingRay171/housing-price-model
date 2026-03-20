import pandas as pd

umi_csv = pd.read_csv("unemployment_medincome2.csv")
price_csv = pd.read_csv("data2.csv")
price_csv_final = pd.DataFrame(columns=[
  "Name", 
  "Median Home Price Q4 2023", 
  "Median Home Payment Q4 2023", 
  "Median Home Payment Q4 2024"
])
umi_csv_names = umi_csv.loc[:, "Name"].to_numpy()
price_csv = price_csv.set_index("County Name")
umi_csv = umi_csv.set_index("Name")
price_csv = price_csv.reindex(umi_csv.index)
price_csv.to_csv("price.csv")
