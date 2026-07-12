import datetime
print("Qiziqarli dastur bo'ldi 😂")
try:
    yil = int(input("Tug'ilgan yilingizni kiriting: "))
    today = datetime.date.today()
    hozirgiYil = int(today.strftime("%Y"))
    if yil > hozirgiYil:
        raise ValueError("Xato qiymat kiritildi!🤔")
    if yil == hozirgiYil:
        raise ValueError("Aldamang!! Bu yil tug'ilmagansiz 😎")
    yosh = (hozirgiYil)-yil
    print(f"{yosh} yoshdasiz akatoy✌️")
except ValueError as v:
    print(f"{v}")