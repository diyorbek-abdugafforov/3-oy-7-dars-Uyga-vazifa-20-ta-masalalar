royxat=[10, 20, 30, 40, 50]
try:
    indeks=int(input("Indeksni kiriting: "))
    print(royxat[indeks])
except IndexError:
    print("Bunday indeks yo'q!")
except ValueError:
    print("Iltimos, indeks uchun butun son kiriting!")