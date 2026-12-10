word = "Donkey"

with open("Chapter 9 - PS/file.txt", "r") as f:
    content = f.read()

contentNew = content.replace(word, "######")

with open("Chapter 9 - PS/file.txt", "w") as f:
    f.write(contentNew)
