import random
kompyuter_soni=random.randint(1,100)
print("Kompyuter 1 dan 100 gacha son o'yladi. Uni topishga harakat qiling!")
print("Sizda 10 ta imkoniyat bor.")
for urinish in range(10):
    foydalanuvchi_soni=int(input(f"{urinish+1}-urinish. Son kiriting: "))
    if foydalanuvchi_soni==kompyuter_soni:
        print(f"Tabriklaymiz! {urinish+1} ta urinishda topdingiz!🤗")
        break 
    elif foydalanuvchi_soni>kompyuter_soni:
        print("Kichikroq!😎")
    else:
        print("Kattaroq!😎")
else:
    print(f"Urinishlar soni tugadi. Son [{kompyuter_soni}] edi. Topolmadiz brat😉")