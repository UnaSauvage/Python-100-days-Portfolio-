import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n")) #52
nr_symbols = int(input(f"How many symbols would you like?\n")) #9
nr_numbers = int(input(f"How many numbers would you like?\n")) #10

#easy level
# password = ""
# for char in range(0, nr_letters):
#     password += random.choice(letters)
#
# for char in range(0, nr_symbols):
#     password += random.choice(symbols)
#
# for char in range(0, nr_numbers):
#     password += random.choice(numbers)
#
# print(password)

#hard level
password_char = []
#and empty list to store the characters of the password because
# I want to create a password that has a mix of letters, symbols, and numbers.
for char in range(0, nr_letters):
    password_char.append(random.choice(letters))

for char in range(0, nr_symbols):
    password_char.append(random.choice(symbols))
    #I am appending the random choice of symbols to the password_char list
    # because I want to create a list of characters that will make up the password.
    # By appending the random choice of symbols to the list, I can later shuffle the list and create a password that
    # has a mix of letters, symbols, and numbers.

for char in range(0, nr_numbers):
    password_char.append(random.choice(numbers))

random.shuffle(password_char)
password = ""
for char in password_char:
    password += char
print(f"Your password is: {password}")

