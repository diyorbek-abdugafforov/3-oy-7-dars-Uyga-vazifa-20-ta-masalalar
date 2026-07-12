import os
HozrgiPapka=os.getcwd()
print(f"Dastur ishga tushgan papka:\n -------\n {HozrgiPapka}  \n -----", end="\n ")
fayllar=os.listdir(HozrgiPapka)
print(f"Papkadagi barcha fayllar ro'yxati:\n ***\n {fayllar} \n***")