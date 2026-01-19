import os
os.system('cls')

with open("fayl4.txt", "r", encoding="utf-8") as f:
    numbers = list(map(int, f.read().split()))


average = sum(numbers) / len(numbers)


print(round(average))