lugat={"ism": "Ali", "yosh": 18, "shahar": "Toshkent"}
kalit=input("Kalitni kiriting (ism;yosh;shahar): ")
try:
    print(lugat[kalit])
except KeyError:
    print("Kalit mavjud emas!!")