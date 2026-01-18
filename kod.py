import random

characters = "+-/*!&$#?=@abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

length = int(input("Enter the desired password length: "))

password = ""

for i in range(length):
    password += random.choice(characters)

print("Generated password:", password)

 
