import random
import string

def Generator_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password ='' .join(random.choice (characters) for _ in range (length))

    return  password

print("generator password")

length = int(input("Enter the password length:"))

if length <4:
    print("password should be at least 4 characters long")
else:
    password = Generator_password(length)
    
    print("your storang password is :",password)