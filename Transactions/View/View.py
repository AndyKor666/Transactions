from Controller.Controller import transfer_money
from decimal import Decimal

def menu():
    while True:
        print("\n=============")
        print("--- BANK --- ")
        print("=============")
        print("PRESS 1 - Transfer Money")
        print("PRESS 0 - EXIT")
        print("-------------")
        choice = input("Choose: ")
        print("-------------")

        if choice == '1':
            try:
                from_id = int(input("From ID: "))
                to_id = int(input("To ID: "))
                amount = Decimal(input("Amount: "))

                result = transfer_money(from_id, to_id, amount)
                print(result)

            except:
                print("ERR: Invalid input . . .")
                print("-------------")

        elif choice == '0':
            print("Goodbye . . .")
            print("-------------")
            print("=============")
            break

        else:
            print("ERR: Invalid option . . .")
            print("-------------")