# Functions -> 4 types

# without parameter, without return
# def sayHello():
#     print("Hello")

# sayHello()
# sayHello()
# sayHello()

# without parameter, with return

# def getUsername():
#     return "Farzeen"

# print(getUsername())

# with parameter, without return

# username = input("Enter your name")

# def displayUsername(name):
#     print("Hello, ", name)

# displayUsername(username)

# with parameter, with return

# def add(a, b):
#     return a+b

# result = add(2,3)
# print(result)

# Task

num = int(input("Enter a number: "))

def checkEvenOdd(num):
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")


checkEvenOdd(num)