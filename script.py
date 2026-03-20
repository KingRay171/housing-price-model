
with open("data.txt") as f:
  lines = []
  for line in f.read().splitlines():
    line_tokens = line.split(", ")
    line_tokens[1] = line_tokens[1].replace(",", "").replace("$", "")
    state = " ".join(line_tokens[1].split(" ")[:-3])
    state+= ", "
    last_three = line_tokens[1].split(" ")[-3:]
    line_tokens[1] = ", ".join(last_three)

    line_tokens = " ".join([line_tokens[0], state + line_tokens[1]])
    lines.append(line_tokens)
  open("data2.txt", "x").write("\n".join(lines))
  
