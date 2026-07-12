import random 
import math
sonlar=[]
for i in range(10):
    sonlar.append(random.randrange(1,100))
orta = math.floor(sum(sonlar)/10)
ortacha = sum(sonlar)/10
print(sonlar)
print(ortacha)
print(f"O'rtacha qiymati = {orta}")
