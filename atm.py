# Create a simple ATM system that:
# Asks the user to enter a PIN (only 3 attempts allowed).
# If the PIN is correct, show a menu using switch-case (match):
# Check Balance
# Deposit
# Withdraw
# Exit
# Implement using functions, loops, conditionals, and match-case.s

def atm():
    pin = "123"
    balance = 5000

    for attempt in range(3):
        enteredPin = input("Enter pin: ")
        if enteredPin == pin:
            print("Login Successfull!")
            break
        else:
            print("Incorrect Pin!")
    else:
        print("Account Blocked!")
        return
    
    while True:
        print("----- ATM Machine ----")
        print("1) Check Balance")
        print("2) Deposite Balance")
        print("3) Withdraw Balance")
        print("4) Exit")

        choice = int(input("Enter choice: "))

        match choice:
            case 1:
                print("Your balance is: ", balance)
            case 2:
                amount = float(input("Enter amount: "))
                balance += amount
                print("Your balance is: ", balance)
            case 3:
                amount = float(input("Enter amount: "))
                if amount <= balance:
                    balance -= amount
                    print("Your balance is: ", balance)
                else:
                    print("Insufficient Balance!")
            case 4:
                print("Thank You")
                break
            case _:
                print("Invalid Choice")

atm()












