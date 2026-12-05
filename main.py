import json


print("========================")
print("PERSONAL EXPENSE TRACKER")
print("========================\n")
with open("expenses.json" , "r") as file:
    expenses_list = json.load(file)
while True:
    

    print(" 1. Add Expense \n 2. View Expense \n 3. Total Expense \n 4. Highest Expense \n 5. Category Summary \n 6. Exit\n 7. Delete Expense\n")

    choice = int(input("Enter your choice: "))
    

    print(f"You selected option: {choice}\n")

    if (choice == 1):
        print("You selected Add Expenses!\n")
        name = input("Enter expense name: ")
        amount = int(input("Enter amount: "))
        category = input("Enter category: ")
        expense = {
                "name" : name,
                "amount" : amount,
                "category" : category
        }
        expenses_list.append(expense)
        with open("expenses.json" , "w") as file:
            json.dump(expenses_list ,file, indent = 4)
        print("Expense added successfully!\n")
        print(expenses_list)


    elif (choice == 2):
        print("You selected View Expense!\n")

        if len(expenses_list) == 0:
            print("No expenses found!")
        else:
            for expense in expenses_list:
                print(expense)
        
    elif (choice == 3):
        print("You selected Total Expense!\n")

        total = 0
        for expense in expenses_list:
            total = total + expense["amount"]
        print(f"Total amount: {total}\n")
        
    elif (choice == 4):
        print("You selected Highest Expense!\n")
        if len(expenses_list) == 0:
            print("No expense found!")
        else:
            highest = 0
            for expense in expenses_list:
                if expense["amount"] > highest:
                    highest = expense["amount"]
                    highest_expense = expense
                    
            print(f"Highest Expense: {highest_expense['name']}")
            print(f"Amount: ₹{highest_expense['amount']}")
    elif (choice == 5):
        print("You selected Category Summary!\n")

        category_summary =  {}
        if len(expenses_list) == 0:
            print("No expense found!")
        else:
            for expense in expenses_list:
                category = expense["category"]

                if category in category_summary:
                    category_summary[category] += expense["amount"]

                else:
                    category_summary[category] = expense["amount"]

        for category , amount in category_summary.items():
            print(f"{category}: {amount}")
        
    elif (choice == 6):
        print("Exiting application\n")
        break
    elif (choice == 7):
        print("You selected Delete Expense!\n")
        name = input("Enter expense name to delete: ")
        if len(expenses_list) == 0:
            print("No expense found!")
        else:
            found = False
            for expense in expenses_list:
                if expense["name"] == name:
                    expenses_list.remove(expense)
                    with open("expenses.json" , "w") as file:
                        json.dump(expenses_list , file , indent = 4)
                    found = True
                    print("Expense deleted successfully!")
                    break
            if found == False:
                print("expense not found!")
    else:
        print("Invalid choice!\n")

    
