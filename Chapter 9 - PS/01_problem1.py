f = open("Chapter 9 - PS/poem.txt")
content = f.read()
if("twinkle" in content):
    print("The word twinkle is pressent in the content")
else:
    print("The word twinkle is not pressent in the content")

f.close()