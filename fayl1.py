import os
os.system('cls')

with open("file1.txt", "r") as f:
    ascii_codes = f.read().split()


text = "".join(chr(int(code)) for code in ascii_codes)

with open("output.txt", "w", encoding="utf-8") as f:
    f.write(text)