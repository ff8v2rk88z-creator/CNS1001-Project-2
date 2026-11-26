import csv
import os


CATEGORIES = ["Food", "Transport", "Data/Airtime", "School", "Other"]
FILE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.csv")
expenses = []
monthly_budget = 0



def get_valid_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))
            if amount <= 0:
                print("Amount must be greater than zero")
            else:
                return amount
        except ValueError:
            print("Please enter a valid number")


def get_valid_choice(prompt, valid_options):
    while True:
        choice = input(prompt).strip()
        if choice in valid_options:
            return choice
        print("Invalid choice. Options:", ", ".join(valid_options))



def main():
    load_data()
    while True:
        show_menu()
        choice = get_valid_choice("Choose 1-9: ", [str(i) for i in range(1, 10)])
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            edit_expense()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            search_by_category()
        elif choice == "6":
            set_budget()
        elif choice == "7":
            show_summary()
        elif choice == "8":
            save_data()
        elif choice == "9":
            save_data()
            print("Goodbye!")
            break


def show_menu():
    print("\n========== EXPENSE TRACKER ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Edit Expense")
    print("4. Delete Expense")
    print("5. Search by Category")
    print("6. Set Monthly Budget")
    print("7. Show Summary")
    print("8. Save Data")
    print("9. Exit")
    print("=====================================")


def add_expense():
    description = input("Enter description: ").strip()
    while not description:
        print("Description cannot be empty")
        description = input("Enter description: ").strip()

    amount = get_valid_amount("Amount: ")
    print("\nCategories:")
    for i, category in enumerate(CATEGORIES, 1):
        print(f"{i}. {category}")

    pick = int(get_valid_choice(
        "Category number: ",
        [str(i) for i in range(1, len(CATEGORIES) + 1)]
    ))
    category = CATEGORIES[pick - 1]
    expenses.append({
        "description": description,
        "amount": amount,
        "category": category
    })
    print("Expense added successfully!")
    check_budget_warning()


def edit_expense():
    if not expenses:
        print("Nothing to edit")
        return

    view_expenses()
    n = int(get_valid_choice(
        "Which number to edit? ",
        [str(i) for i in range(1, len(expenses) + 1)]
    )) - 1

    new_description = input("New description (blank to keep old): ").strip()
    if new_description:
        expenses[n]["description"] = new_description

    new_amount = input("New amount (blank to keep old): ").strip()
    if new_amount:
        while True:
            try:
                amount = float(new_amount)
                if amount <= 0:
                    print("Amount must be greater than zero")
                    new_amount = input("New amount: ")
                else:
                    expenses[n]["amount"] = amount
                    break
            except ValueError:
                print("Please enter a valid number")
                new_amount = input("New amount: ")

    print("\nCategories:")
    for i, category in enumerate(CATEGORIES, 1):
        print(f"{i}. {category}")

    new_category = input("New category number (blank to keep old): ").strip()
    if new_category:
        pick = int(get_valid_choice(
            "New category number: ",
            [str(i) for i in range(1, len(CATEGORIES) + 1)]
        ))
        expenses[n]["category"] = CATEGORIES[pick - 1]

    print("Expense updated successfully!")


def delete_expense():
    if not expenses:
        print("Nothing to delete")
        return

    view_expenses()
    n = int(get_valid_choice(
        "Which number to delete? ",
        [str(i) for i in range(1, len(expenses) + 1)]
    )) - 1

    confirm = get_valid_choice("Are you sure? (y/n): ", ["y", "n"])
    if confirm == "y":
        expenses.pop(n)
        print("Deleted successfully!")


def save_data():
    try:
        with open(FILE_PATH, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["description", "amount", "category"])
            for expense in expenses:
                writer.writerow([
                    expense["description"],
                    expense["amount"],
                    expense["category"]
                ])
        print("Data saved successfully!")
    except OSError as error:
        print("Could not save:", error)


def load_data():
    if not os.path.exists(FILE_PATH):
        return

    try:
        with open(FILE_PATH, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            expenses.clear()
            for row in reader:
                try:
                    amount = float(row["amount"])
                    description = row["description"]
                    category = row["category"]
                    if (amount <= 0 or not description.strip()
                            or category not in CATEGORIES):
                        raise ValueError("Invalid expense data")
                    expenses.append({
                        "description": description,
                        "amount": amount,
                        "category": category
                    })
                except (ValueError, KeyError, TypeError):
                    print("Warning: Invalid row skipped")
    except OSError:
        print("Could not load file, starting empty")



def view_expenses():
    if not expenses:
        print("No expenses yet")
        return

    print("\n========== EXPENSE LIST ==========")
    print(f"{'No.':<5}{'Description':<22}{'Amount':<12}{'Category'}")
    print("-" * 60)
    total = 0
    for i, expense in enumerate(expenses, 1):
        print(
            f"{i:<5}"
            f"{expense['description']:<22}"
            f"{expense['amount']:<12.2f}"
            f"{expense['category']}"
        )
        total += expense["amount"]

    print("-" * 60)
    print(f"Total Expenses: {total:.2f}")


def search_by_category():
    print("\nCategories:")
    for i, category in enumerate(CATEGORIES, 1):
        print(f"{i}. {category}")

    pick = int(get_valid_choice(
        "Category number: ",
        [str(i) for i in range(1, len(CATEGORIES) + 1)]
    ))
    category = CATEGORIES[pick - 1]
    matches = [
        expense for expense in expenses
        if expense["category"] == category
    ]

    if not matches:
        print("No expenses in", category)
    else:
        subtotal = 0
        print(f"\nExpenses in {category}:")
        for expense in matches:
            print(
                f"{expense['description']} - "
                f"{expense['amount']:.2f}"
            )
            subtotal += expense["amount"]
        print(f"Category Subtotal: {subtotal:.2f}")


def set_budget():
    global monthly_budget
    monthly_budget = get_valid_amount("Monthly budget: ")
    print(f"Budget set to {monthly_budget:.2f}")


def show_summary():
    if monthly_budget == 0:
        print("Set a budget first (option 6)")
        return

    totals = {category: 0 for category in CATEGORIES}
    for expense in expenses:
        totals[expense["category"]] += expense["amount"]

    spent = sum(totals.values())
    remaining = monthly_budget - spent
    percent = (spent / monthly_budget) * 100

    print("\n========== EXPENSE SUMMARY ==========")
    for category, total in totals.items():
        print(f"{category}: {total:.2f}")
    print("-------------------------------------")
    print(f"Monthly Budget: {monthly_budget:.2f}")
    print(f"Total Spent: {spent:.2f}")
    print(f"Remaining Budget: {remaining:.2f}")
    print(f"Budget Used: {percent:.2f}%")
    check_budget_warning()


def check_budget_warning():
    if monthly_budget == 0:
        return

    spent = sum(expense["amount"] for expense in expenses)
    percent = (spent / monthly_budget) * 100
    if percent >= 100:
        print("WARNING: You have passed your budget!")
    elif percent >= 80:
        print("WARNING: You have used 80% of your budget")


if __name__ == "__main__":
    main()
