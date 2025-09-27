# ========================================
# Personal Finance Tracker
# Group Project - CCS1102
# ========================================

# ================================
# Student A - Chiluya Mkandawire
# ================================

# Global variables
monthly_income = 0.0
total_expenses = 0.0
savings_goal = 0.0

# List to store expenses (as dictionaries)
expenses = []

def add_income(amount):
    """Add income to the monthly total."""
    global monthly_income
    if amount > 0:
        monthly_income += amount
        print(f"Income of {amount} added. Total income: {monthly_income}")
    else:
        print("Income amount must be positive.")

def add_expense(category, amount, date):
    """Add a new expense record."""
    global total_expenses
    if amount > 0:
        expense = {"Category": category, "Amount": amount, "Date": date}
        expenses.append(expense)
        total_expenses += amount
        print(f"Expense of {amount} for {category} on {date} added.")
    else:
        print("Expense amount must be positive.")

def input_income():
    """Prompt user to enter income amount."""
    try:
        amount = float(input("Enter income amount: "))
        add_income(amount)
    except ValueError:
        print("Invalid input. Please enter a number.")

def input_expense():
    """Prompt user to enter an expense (category, amount, date)."""
    category = input("Enter expense category (e.g., Food, Transport): ")
    try:
        amount = float(input("Enter expense amount: "))
        date = input("Enter date (YYYY-MM-DD): ")
        add_expense(category, amount, date)
    except ValueError:
        print("Invalid input. Please enter numbers for amount.")

# ================================
# Student B - Amideos Nshikita 
# ================================

def search_expenses_by_category():
    """Search and display expenses by category."""
    search_category = input("Enter category to search: ")
    found = False
    print(f"\nExpenses in category: {search_category}")
    for expense in expenses:
        if expense["Category"].lower() == search_category.lower():
            print(f"Amount: K{expense['Amount']} on {expense['Date']}")
            found = True
    if not found:
        print("No expenses found in this category.")

def show_expenses(expenses):
    """Display all expenses in a numbered list."""
    print("\nYour Expenses:")
    for i, expense in enumerate(expenses):
        print(f"{i}. {expense['Date']} - {expense['Category']} - K{expense['Amount']}")

def update_expense(index, category, amount, date):
    """Update an existing expense record."""
    if 0 <= index < len(expenses):
        expenses[index] = {"Category": category, "Amount": amount, "Date": date}
        global total_expenses
        total_expenses = sum(expense["Amount"] for expense in expenses)
        print("Expense updated successfully.")
    else:
        print("Invalid expense index.")

# ================================
# Student C - Lotie Nkhoma 
# ================================

def display_expenses():
    """Display all expenses."""
    print("\nAll Expenses:")
    for i, expense in enumerate(expenses):
        print(f"{i}. {expense['Date']} - {expense['Category']} - K{expense['Amount']}")

def display_expenses_above_threshold(threshold):
    """Display expenses above a given threshold."""
    print(f"\nExpenses above K{threshold}:")
    for expense in expenses:
        if expense["Amount"] > threshold:
            print(f"{expense['Date']} - {expense['Category']} - K{expense['Amount']}")

def adjust_expense(index, new_amount):
    """Adjust an expense amount with validation."""
    global total_expenses
    if 0 <= index < len(expenses):
        if new_amount >= 0:
            expenses[index]["Amount"] = new_amount
            total_expenses = sum(expense["Amount"] for expense in expenses)
            print("Expense adjusted successfully.")
        else:
            print("New amount must be >= 0.")
    else:
        print("Invalid expense index.")

# ================================
# Student D - Kalwa Simwanza 
# ================================

def recalculate_total_expenses():
    """Helper to recalc total expenses."""
    global total_expenses
    total_expenses = sum(expense["Amount"] for expense in expenses)

def check_budget():
    """Check if expenses exceed income."""
    if total_expenses > monthly_income:
        print("Alert: You are overspending!")
    else:
        balance = monthly_income - total_expenses
        print(f"You are within budget. Remaining balance: K{balance}")

# ================================
# Student E - Honest Mwanza 
# ================================

def main_menu():
    """Main menu loop."""
    while True:
        print("\n==== Personal Finance Tracker ====")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. Search Expenses")
        print("4. Update/Delete Expense")
        print("5. View Summaries")
        print("6. Set Savings Goal")
        print("7. Check Budget")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            input_income()
        elif choice == "2":
            input_expense()
        elif choice == "3":
            search_expenses_by_category()
        elif choice == "4":
            show_expenses(expenses)
            try:
                index = int(input("Enter the expense index to update: "))
                category = input("Enter new category: ")
                amount = float(input("Enter new amount: "))
                date = input("Enter new date (YYYY-MM-DD): ")
                update_expense(index, category, amount, date)
            except ValueError:
                print("Invalid input.")
        elif choice == "5":
            display_expenses()
            try:
                threshold = float(input("\nEnter threshold amount to filter expenses: "))
                display_expenses_above_threshold(threshold)
            except ValueError:
                print("Invalid threshold.")
        elif choice == "6":
            try:
                global savings_goal
                savings_goal = float(input("Enter your savings goal: "))
                print(f"Savings goal set to K{savings_goal}")
            except ValueError:
                print("Invalid input.")
        elif choice == "7":
            check_budget()
        elif choice == "8":
            print("\nFinal Data:")
            print("Income:", monthly_income)
            print("Total Expenses:", total_expenses)
            print("Expenses List:", expenses)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# ================================
# Run Program
# ================================
if __name__ == "__main__":
    main_menu()
