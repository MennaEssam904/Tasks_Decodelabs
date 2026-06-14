import random
import string 


while True:
    password_in=int(input("Enter the password : "))
    character=string.ascii_letters +string.digits

    password=" "

    for i in range(password_in):
        password+=random.choice(character)
   
    print("Generated password ", password)

