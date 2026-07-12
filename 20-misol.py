import random
kompyuter_soni=random.randint(1,100)
imkoniyatlar=5
urinishlar=0
print("Men 1 dan 100 gacha son o'yladim. 5 ta imkoniyatingiz bor🧐: ")
while urinishlar<imkoniyatlar:
    try:
        taxmin=input(f"Urinish {urinishlar+1}. Son kiriting: ")
        taxmin=int(taxmin)  
    except ValueError:
        print("Iltimos, son kiriting!")
        continue  
    urinishlar+=1
    if taxmin==kompyuter_soni:
        print(f"Tabriklaymiz! {urinishlar} ta urinishda topdingiz!🤗")
        break
    elif taxmin>kompyuter_soni:
        print("Kichikroq!")
    else:
        print("Kattaroq!")
else:
    print(f"Urinishlar soni tugadi.😂 Son [{kompyuter_soni}] edi.")