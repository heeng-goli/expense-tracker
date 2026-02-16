# to welcome cousomers
from sys import exception


expense_list = []
print("Welcome to Expense Tracker  !")


# show menu
while True:
    print("\nMenu:")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")
    # add expense
    if choice == '1':
        try:
            amount = float(input("Enter expense amount: "))
            category = input("Enter expense category: ")
            date = input("Enter expense date (YYYY-MM-DD): ")
            expense_list.append({"amount":amount,"category":category,"date":date})
            print("Expense added successfully!")
        except ValueError as err:
            print(f"Invalid input as {err}. Please try again.")
    # view expenses
    elif choice == '2':
        if not expense_list:
            print("No expenses recorded yet.")
        else:
            print ("\nExpenses:")
            for expense in expense_list:
                print(f"Amount: {expense['amount']},\n Category: {expense['category']},\n Date: {expense['date']}")
    # exit
    elif choice == '3':
        print("Thank you for using Expense Tracker. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 3.")
        
               

    