with open("data.txt", "r") as f:
    content = f.read()

words = content.split()
print("Wordcount:", len(words))
