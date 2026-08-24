print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")
bill = 0

if size == "S": # == the double equal sign is used to check if the value of size is equal to "S"
    bill += 15 # the += operator is used to add the value of 15 to the variable bill
elif size == "M": #elif is used to check if the value of size is equal to "M"
    bill += 20
else: #else is used to check if the value of size is equal to "L"
    bill += 25

if pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3

if extra_cheese == "Y":
    bill += 1
print(f"Your final bill is: ${bill}.")
