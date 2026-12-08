import random
import string

print("================================")
print("       PASSWORD GENERATOR")
print("================================")

length = int(input("Enter password length: "))
characters = string.ascii_letters + string.digits + string.punctuation
password = ''.join(random.choice(characters) for i in range(length))
print("\nYour Generated Password Is:")
print(password)

print("\nPassword Generated Successfully!")
