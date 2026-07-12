sonlar=[]
i=1
while i<=3:
    try:
        son=float(input(f"{i}-sonni kiriting: "))
        sonlar.append(son)
        i+=1  
    except ValueError:
        print("Xato, faqat son kiritish mumkin!")

print("Kiritilgan sonlar ro'yxati:", sonlar)