try:
    parol=input("Parol kiriting: ")
    if len(parol)<6:
        raise ValueError("Parol 6 ta belgidan kam bo'lmasligi kerak!")
    print("Parol muvaffaqiyatli qabul qilindi.")
except ValueError as xato:
    print(f"Xatolik yuz berdi: {xato}")