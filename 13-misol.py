try:
    son1=float(input("Birinchi sonni kiriting: "))
    son2=float(input("Ikkinchi sonni kiriting: "))
    natija=son1/son2
    print(f"Natija: {natija}")
except ZeroDivisionError:
    print("Nolga bo'lib bo'lmaydi! ")
except ValueError:
    print("Son kiriting! ")