with open("Chapter 9 - PS/this.txt") as f:
    content = f.read()

with open("Chapter 9 - PS/this_copy.txt", "w") as f:
    content = f.write(content)
