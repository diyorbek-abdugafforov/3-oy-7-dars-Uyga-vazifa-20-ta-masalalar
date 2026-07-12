import datetime

today=datetime.date.today()
print(today)
hafta=today.weekday()
print(hafta)
if hafta==0:
    print("Bugun dushanba, yana ish😂")
elif hafta==5:
    print("Bugun shanba dam oling siz ham odamsiz")
elif hafta==6:
    print("Bugun Yakshanba, Dam oling ertaga ishga chiqasiz")
else:
    print("Charchamang, ishlashda davom eting, sizni muvaffaqiyat kutmoqda...")