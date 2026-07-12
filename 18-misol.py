import math
try:
    son=float(input("Son kiriting: "))
    if son<0:
        raise ValueError("Manfiy sonning kvadrat ildizi yo'q (haqiqiy sonlarda)!")
    ildiz=math.sqrt(son)
    print(f"Kvadrat ildizi: {ildiz}")
except ValueError as xato:
    print(f"{xato}")