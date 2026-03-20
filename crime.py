import csv

with open("crime.csv") as csvfile:
  spamreader = csv.reader(csvfile)
  lines = [f"{row[2]} {row[1]}, {row[3]}" for row in spamreader]
  open("crime2.csv", "x").write('"Name", "Violent Crime Per 1,000"\n' + "\n".join(lines[1:]))