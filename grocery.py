# Create a program where:
# A grocery store has a predefined price list.
# User enters the item name and quantity.
# The program calculates the bill using a function.
# It asks the user repeatedly until they type “exit”.

def groceryBilling():
    prices = {
        "apple" : 100,
        "banana" : 200,
        "eggs" : 50
    }

    totalBill = 0

    while True:
        item = input("Enter item: ").lower()

        if item == "exit":
            break

        if item in prices:
            qty = int(input("Enter quantity: "))
            totalBill += prices[item] * qty
        else:
            print("Item doesnt exist")
    print("Total Bill: ", totalBill)
groceryBilling()