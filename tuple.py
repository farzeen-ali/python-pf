# Tuples

numbers = (1,2,4,7)
# numbers = (1,)
# print(numbers[2])
# print(numbers[1:3])
# for num in numbers:
#     print(num)

# a = (1,2,3)
# b = (4,5,6)
# print(a + b)
# print(a * 2)

# nested
# nested = (("a", "b", "c") , (1,2,3))

# print(nested[0][1])
# print(nested[1][2])

# destruct
# person = ("Ali", 23, True)
# name, age, status = person
# print(name)
# print(age)
# print(status)

# numbers = (1,2,3,3,3,3)
# num = int(input("Enter a value: "))
# total = numbers.count(num)
# print(total)

cities = ("Karachi", "Lahore", "Islamabad")

city = input("Enter a city: ")

if city in cities:
    print(city, 'is exist in Tuple')
else:
    print(city, 'is not exist in Tuple')