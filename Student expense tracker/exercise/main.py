# Student Expense Tracker

expenses = []

# Function to add expense
def add_expense():
    amount = float(input("Enter expense amount: ₹"))
    expenses.append(amount)
    print("Expense added successfully!\n")

# Function to show all expenses
def view_expenses():
    if len(expenses) == 0:
        print("No expenses found.\n")
    else:
        print("\nYour Expenses:")
        for i in range(len(expenses)):
            print(f"{i + 1}. ₹{expenses[i]}")
        print()

# Function to calculate total
def calculate_total():
    total = sum(expenses)
    print(f"Total Expense: ₹{total}\n")

# Function to calculate average
def calculate_average():
    if len(expenses) == 0:
        print("No expenses to calculate average.\n")
    else:
        avg = sum(expenses) / len(expenses)
        print(f"Average Expense: ₹{avg:.2f}\n")

# Main menu
def show_menu():
    print("===== Student Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Average Expense")
    print("5. Exit")

# Main program
def main():
    while True:
        show_menu()

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            calculate_total()

        elif choice == "4":
            calculate_average()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Try again.\n")

# Run program
if __name__ == "__main__":
    main()
