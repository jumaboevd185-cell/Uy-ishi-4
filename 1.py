import os
os.system("cls")
cars = {
    "Malibu": 35000,
    "Spark": 12000,
    "Cobalt": 18000,
    "Tracker": 28000
}

print("Eng qimmat,", max(cars,key=cars.get))
print("eng arzon: ", min(cars, key=cars.get))
print("O'rtacha qiymat: ", sum(cars.values()) / len(cars))