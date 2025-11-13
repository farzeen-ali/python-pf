# Loops:

# for i in range(1,6):
#     print(i)


# while loop

# password = ""

# while password != "1234":
#     password = input("Enter Password: ")

# print("Login!")

# for in

# fruits = ["Apple", "Mango", "Strawberry"]

# for fruit in fruits:
#     print(fruit)

# break & continue
# for i in range(1,6):
#     if(i == 3):
#         # continue
#         break
#     print(i)

# Task

correctPassword = "1234"
attempts = 0

while attempts < 3:
    password = input("Enter password: ")

    if password == correctPassword:
        print("Login!")
        break
    else:
        print("Wrong Password!")
        attempts +=1
if attempts == 3:
    print("Account Blocked!")









