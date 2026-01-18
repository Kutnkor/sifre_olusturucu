import random

karakterler = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

uzunluk = int(input("İstediğiniz uzunluğu girin"))

parola = ""

for i in range(uzunluk):
    parola += random.choice(karakterler)


print("Oluşturulan parolalar", parola)
 