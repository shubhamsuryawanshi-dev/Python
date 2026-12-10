with open("Chpater 9 - PS/old.txt") as f:
    content = f.read()

with open("Chpater 9 - PS/renamed_by_python.txt") as f:
    f.write(content)