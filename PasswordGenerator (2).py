import random

numbers = "123456789"
symbols = "#$%&!"
Name = input("Enter Text? ")


combine = numbers + symbols

length = 6
password = "".join(random.sample(combine, length))

print("Your brand new password: " + Name + password)





