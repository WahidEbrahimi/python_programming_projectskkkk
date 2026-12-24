#line = "Ahamd\n"
#print(line)
#print(repr(line))
#print(line.strip())
#print(line.lstrip("\n"))
#print(line.rstrip("\n"))

with open(
    "student.txt",
    "w",
    encoding="utf-8",
) as file:
    file.write("Ahmad  ")
    file.write("Amiri")
    file.write("\n")
    file.readline()