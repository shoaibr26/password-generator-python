import random
import string

length = int(input("How Long password should be: "))
character = string.ascii_letters + string.punctuation + string.digits
password = ""

for i in range(length):
    password += random.choice(character)
print("Here is Your Password: ", password)
