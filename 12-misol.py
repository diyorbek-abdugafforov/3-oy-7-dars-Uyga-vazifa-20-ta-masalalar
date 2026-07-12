while True:
    try:
        son=int(input("Son kiriting: "))
        print(f"Rahmat! Siz {son} sonini kiritdingiz.")
        break
    except ValueError:
        print("Iltimos, son kiriting!")