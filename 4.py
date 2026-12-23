import os
os.system("cls")

professions = {
    "Bill Gates": "Dasturchi",
    "Cristiano Ronaldo": "Futbolchi",
    "Elon Musk": "Tadbirkor",
    "Messi": "Futbolchi"
}

ism=input("Ismingizni kiriting:")
if ism in professions:
    print(professions[ism])
else:
    print("Bunday shaxs yoq")
     