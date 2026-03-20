import csv

data1 = open("modeldata.csv")
data2 = open("propcrime.csv")
data3 = [
  ",".join(value1 + value2[1:2]) 
  for (value1, value2) 
  in zip(csv.reader(data1), csv.reader(data2))
]
open("modeldata2.csv", "x").write("\n".join(data3))