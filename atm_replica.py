"""
Program to replicate a real ATM using currency from game of thrones
"""

print("Welcome to the iron bank of Bravos")
balance = 400
restart = "y"
customer_pin = 1345
option = 0
chance = 0
while chance < 3 and option != 4 and restart != "n":
    if chance <= 2:
        pin = int(input("Enter pin > "))  # Asking for pin to your bank account
    if pin == customer_pin:  # if pin is correct
        while restart == "y":
            """
            Options that customer can choose
            """
            print("Press 1 for withdrawal")
            print("press 2 for deposit")
            print("press 3 to check balance")
            print("press 4 to return card")
            option = int(input("> "))  # Asking customer to choose  option
            if option == 1:
                amount = float(input("Amount to withdraw (GC10, GC20, GC50, GC100, for other amount press 1): "))
                if amount == 1:
                    amount = float(input("Input amount to withdraw: "))
                    balance = balance - amount
                    print("....")
                    print("Transaction successful...")
                    print("please take your cash")
                    restart = input("input y to restart and n: ")
                else:
                    balance = balance - amount
                    print("....")
                    print("Transaction successful...")
                    print("please take your cash")
                    restart = input("input y to restart and n: ")
            elif option == 2:
                deposit = float(input("Enter amount to deposit: "))
                balance = balance + deposit
                print("....")
                print(f'you have successfully deposited GC{deposit}, your balance is now GC{balance}')
                restart = input("input y to restart and n: ")
            elif option == 3:
                print(f'Your balance is GC{balance}')
                restart = input("input y to restart and n: ")
            elif option == 4:
                print("....")
                print("Please take your card..")
                print("Thank you for your service")
                break
            else:
                print("....")
                print("Enter correct option...")
                restart = "y"
            if restart == "n":
                print("Thank you for banking with us")
                break
    elif pin != customer_pin and chance <= 2:
        print("Incorrect pin..")
        if chance == 2:
            print('Sorry you have entered the incorrect pin too many times')
        chance = chance + 1

