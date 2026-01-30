import random

# Input password length
length = int(input("Enter password length: "))

# Characters for password
chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

# Generate password
password = ""
for i in range(length):
    password += random.choice(chars)

# Display password
print("Generated Password:", password)
