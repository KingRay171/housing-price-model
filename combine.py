import pandas

crime_csv = pandas.read_csv("crime2.csv")
popden_csv = pandas.read_csv("popdensity2.csv")
grad_csv = pandas.read_csv("gradrate2.csv")
umi_csv = pandas.read_csv("unemployment_medincome2.csv")
lifeex_csv = pandas.read_csv("lifeexpectancy.csv", keep_default_na=True, na_values="N/A")
propcrime_csv = pandas.read_csv("propcrime.csv")
price_csv = pandas.read_csv("price.csv")
final_csv = crime_csv
final_csv = final_csv.drop("000", axis="columns")
final_csv = final_csv.rename({'Violent Crime Per 1': 'Violent Crime per 1000'}, axis="columns")
final_csv["Population Density"] = popden_csv.loc[:, "Population Density"]
final_csv["Graduation Rate"] = grad_csv.loc[:, "Graduation Rate"]
final_csv["Unemployment Rate (%)"] = umi_csv.loc[:, "Unemployment"]
final_csv["Median Income"] = umi_csv.loc[:, "Median Income"]
final_csv["Median Income as % of State MI"] = umi_csv.loc[:, "Median Income as Pct of State"]
final_csv["Life Expectancy"] = lifeex_csv.loc[:, "Life Expectancy"]
final_csv["Property Crime per 1000"] = propcrime_csv.loc[:, "Property Crime per 1000"]
final_csv["Median Home Price 2023"] = price_csv.loc[:, "Median Home Price Q4 2023"]
final_csv["Median Home Payment 2023"] = price_csv.loc[:, "Median Home Payment Q4 2023"]

test = pandas.concat([crime_csv, popden_csv, grad_csv, umi_csv, lifeex_csv, propcrime_csv, price_csv], axis=1)
for value in test.values:
  if(
    value[0].split(" ")[0] != value[3].split(" ")[0] or
    value[3].split(" ")[0] != value[5].split(" ")[0] or
    value[5].split(" ")[0] != value[7].split(" ")[0] or
    value[7].split(" ")[0] != value[11].split(" ")[0] or
    value[11].split(" ")[0] != value[13].split(" ")[0]
  ):
    print(value)
# crime_csv.to_csv("finaldata.csv")
final_csv.iloc[:, 1:].to_csv("modeldata.csv")
