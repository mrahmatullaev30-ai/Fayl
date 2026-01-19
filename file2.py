import os
os.system('cls')

with open("text.txt", "w") as f:
    f.write("""Python — turli sohalar uchun yuqori darajadagi umumiy maqsadli dasturlash tili.
Uning dizayn falsafasi muhim chekinishdan foydalangan holda kodning o'qilishiga urg'u beradi.
Shuningdek Python deyarli barcha platformalarda ishlay oladi, xususan Windows, Linux, Mac OS.""")
    
word = input("So'z kiriting: ").lower()

with open("text.txt", "r") as f:
    text = f.read().lower()

if text.find(word) != -1:
    print("Siz kiritgan so'z faylda bor.")
else:
    print("Siz kiritgan so'z faylda yo'q.")