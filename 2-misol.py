import math
try:
    a=float(input("Sonni kiriting: "))
    d=math.ceil(a)
    e=math.floor(a)
    print(f"Yuqoriga yaxshlitlash={d}")
    print(f"Pastga yaxshlitlash={e}")
except ValueError:
    print("Faqat son kiriting!: ")