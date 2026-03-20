import csv

with open("popdensity.csv") as csvfile:
  lines = [f"{row[5]} {row[2]}, {row[6]}" for row in csv.reader(csvfile)]
  open("popdensity2.csv", "x").write('"Name", "Population Density"\n' + "\n".join(lines[1:]))