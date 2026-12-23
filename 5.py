import os
os.system("cls")
car_count = {
    "Chevrolet": 120,
    "Toyota": 95,
    "BMW": 60,
    "Kia": 75
}
print(max(car_count, key=car_count.get))
print(min(car_count, key=car_count.get))