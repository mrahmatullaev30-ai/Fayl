import os
os.system('cls')

with open("input.txt", "r") as f:
    text = f.read()

result = text.title()

with open("output.txt", "w", encoding="utf-8") as f:
    f.write(result)