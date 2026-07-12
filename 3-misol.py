import random
sonlar = []
for son in range(5):  
    sonlar.append(random.randrange( 1 , 100))
yigindi = sum(sonlar)
print(f"1 dan 100 gacha 5 ta sonlar={sonlar}\nBu sonlar yig'indisi={yigindi}")