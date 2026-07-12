try:
    yosh=int(input("Yoshingizni kiriting: "))
    if yosh<0 or yosh>120:
        raise ValueError("Yosh chegaradan chiqib ketdi!")
    print(f"Sizning yoshingiz: {yosh}")
except ValueError as xato:
    print(f"Xato: {xato}")
finally:
    print("Tekshiruv tugadi")