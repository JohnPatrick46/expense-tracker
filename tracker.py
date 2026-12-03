#Expense Tracker Installment 6: The Tracker's End
#Author: John Patrick B. Escandor
#Every job will have its function

def print_banner():
    """Prints the banner of the expense tracker"""
    print("=" * 40)
    print("EXPENSE TRACKER".center(40))
    print("Be Smart, Save Smart".center(40))
    print("=" * 40)

def print_menu():
    """Prints the menu of the expense tracker"""
    print("\nMAIN MENU")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Spent")
    print("4. Exit")

    return input("Choose 1-4: ")

def calculate_tax(subtotal, tax_percent):
    """Calculates the tax based on the subtotal and tax percentage"""
    return subtotal * (tax_percent / 100)

def size_message(amount):
    """Will put out a message based on the size of the expense"""
    if amount > 200:
        return "\N{SPACE}Huge expense - are you sure?"
    elif amount > 100:
        return "\N{SPACE}Big expense."
    elif amount > 50:
        return "\N{SPACE}Moderate expense."
    else:
        return "\N{SPACE}Small expense."

def add_expense(expenses):
    """Stores the expense recorded in the expenses list"""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    print(size_message(amount))
    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }
    expenses.append(expense)

def show_expenses(expenses):
    """Displays the recorded expenses"""
    if len(expenses) == 0:
        print("\N{SPACE}No expenses recorded.")
    else:
        print("\nRECORDED EXPENSES")

        for index, expense in enumerate(expenses, start=1):
            print(
                f"\N{SPACE}{index}. {expense['item']} - "
                f"${expense['amount']:.2f} "
                f"({expense['category']})"
            )

def show_total(expenses, tax_percent, budget):
    """Calculates and displays the total expenses, tax, and budget status"""
    count = len(expenses)
    subtotal = sum(expense["amount"] for expense in expenses)

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget
    left = budget - total

    print(f"\N{SPACE}{'Expenses:':<16}{count}")
    print(f"\N{SPACE}{'Subtotal:':<16}${subtotal:.2f}")
    print(f"\N{SPACE}{f'Tax ({tax_percent:.1f}%):':<16}${tax:.2f}")
    print(f"\N{SPACE}{'Grand total:':<16}${total:.2f}")

    if over_budget:
        print(f"\N{SPACE}Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.9:
        print(f"\N{SPACE}Careful: only ${left:.2f} left.")
    else:
        print(f"\N{SPACE}Within budget: ${left:.2f} left.")

def print_footer():
    """Prints the footer of the expense tracker"""
    print("-" * 40)
    print("Made by: John Patrick B. Escandor | Installment 6")
    print("=" * 40)

def main():
    """Main function to run the expense tracker"""
    expenses = []
    print_banner()

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"\nWelcome, {name}!")

    choice = ""
    while choice != "4":
        choice = print_menu()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer()

        else:
            print("Please choose 1, 2, 3 or 4.")

main()