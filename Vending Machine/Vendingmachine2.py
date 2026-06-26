import os

os.system("cls" if os.name =="nt" else "clear")


vending_items = {

    "R1": {"name": "Chips", "price": 1.50},

    "R2": {"name": "Chocolate", "price": 2.00},

    "R3": {"name": "Soda", "price": 1.75},

    "R4": {"name": "Water", "price": 1.00},

    "R5": {"name": "Candy", "price": 0.75}

}


print("===== WELCOME TO PYTHON VENDING MACHINE =====")


while True:

    print("\nAvailable Items:")

    for code, item in vending_items.items():

        print(f"{code}: {item['name']} - ${item['price']:.2f}")


    selected_code = input("Enter the code of the item you want: ").upper()


    if selected_code in vending_items:

        selected_item = vending_items[selected_code]

        price = selected_item["price"]


        print(f"You selected {selected_item['name']} which costs ${price:.2f}")


        total_inserted = 0.0


        while round(total_inserted, 2) < price:

            try:

                money_inserted = float(input("Please enter your money: $"))


                if money_inserted <= 0:

                    print("Invalid amount! Please enter a positive value.")

                    continue


                if money_inserted > 10000:

                    print("Amount too large! Please enter a reasonable amount.")

                    continue


                total_inserted += money_inserted


                if round(total_inserted, 2) < price:

                    shortage = round(price - total_inserted, 2)

                    print(f"Insufficient money. You need ${shortage:.2f} more.")


            except ValueError:

                print("Invalid input! Please enter a numeric value.")

                continue


        change = round(total_inserted - price, 2)

        print(f"Thank you for your purchase! Please take your {selected_item['name']}.")


        if change > 0:

            print(f"Your change is: ${change:.2f}")


    else:

        print("Invalid code! Please select a valid item from the menu.")


    another = input("\nDo you want to buy another item? (yes/no): ").lower()

    if another != "yes":

        print("Thank you for using the vending machine. Goodbye!")

        break