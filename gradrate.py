import csv

with open("gradrate.csv") as csvfile:
  spamreader = csv.reader(csvfile)
  lines = [f"{row[1]} {row[0]}, {row[3]}" for row in spamreader]
  open("gradrate2.csv", "x").write('"Name", "Graduation Rate"\n' + "\n".join(lines[1:]))