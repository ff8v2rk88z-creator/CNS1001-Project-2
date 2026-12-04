# CNS1001 Contemporary Programming, Project 2
# Student Budget Tracker
# Group members: Daniel Leung, Mourique Ritchie, Kanye Taylor, Marquis Forrest
# Python version: (3.14(64-bit))
#
# What it does: a student can log expenses, set a monthly budget and see
# how much is left. Expenses are saved to expenses.csv and the budget is
# saved to budget.txt, so both are still there the next time the program runs
#
# Who wrote what:
#   Kanye   - input validation, view_expenses, search_by_category
#   Ritchie - main, show_menu, add/edit/delete, save_data, load_data
#   Daniel  - set_budget, show_summary, check_budget_warning
#   Marquis - Pseudocode, load_budgetd

import csv
import math
import os


# ---------- Shared setup ----------

CATEGORIES = ["Food", "Transport", "Data/Airtime", "School", "Other"]

# The data files sit in the same folder as this script, so no path is hard-coded
BASE_FOLDER = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_FOLDER, "expenses.csv")
BUDGET_PATH = os.path.join(BASE_FOLDER, "budget.txt")

expenses = []        # list of dictionaries: description, amount, category
monthly_budget = 0   # 0 means the user has not set a budget yet


# ---------- Input validation (Kanye) ----------

def get_valid_amount(prompt, allow_blank=False):
    """Keep asking until the user enters a number greater than zero.
    If allow_blank is True, an empty answer returns None (used when editing)."""
    while True:
        text = input(prompt).strip()
        if allow_blank and text == "":
            return None
        try:
            amount = float(text)
            # float() accepts words like "nan" and "inf", so we block those here
            if not math.isfinite(amount):
                print("Please enter a valid number")
            elif amount <= 0:
                print("Amount must be greater than zero")
            else:
                return amount
        except ValueError:
            print("Please enter a valid number")


def get_valid_choice(prompt, valid_options, allow_blank=False):
    """Keep asking until the answer is one of valid_options.
    The answer is trimmed and made lowercase, so "Y" works the same as "y".
    If allow_blank is True, an empty answer is accepted and returned as ""."""
    while True:
        choice = input(prompt).strip().lower()
        if allow_blank and choice == "":
            return ""
        if choice in valid_options:
            return choice
        print("Invalid choice. Options:", ", ".join(valid_options))


# ---------- Core program (Ritchie) ----------

def main():
    """Load saved data, then keep showing the menu until the user exits."""
    load_data()
    try:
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
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C or Ctrl+D: save and leave cleanly instead of crashing
        print("\nProgram interrupted. Saving your data first...")
        save_data()


def show_menu():
    """Print the main menu."""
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
    """Ask for a description, amount and category, then add it to the list."""
    description = input("Enter description: ").strip()
    while not description:
        print("Description cannot be empty")
        description = input("Enter description: ").strip()

    amount = get_valid_amount("Amount: ")

    # Show the categories as a numbered list so the user just types a number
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
    """Let the user change an existing expense. A blank answer keeps the old value."""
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

    # get_valid_amount returns None when the user leaves it blank
    new_amount = get_valid_amount("New amount (blank to keep old): ", allow_blank=True)
    if new_amount is not None:
        expenses[n]["amount"] = new_amount

    print("\nCategories:")
    for i, category in enumerate(CATEGORIES, 1):
        print(f"{i}. {category}")

    new_category = get_valid_choice(
        "New category number (blank to keep old): ",
        [str(i) for i in range(1, len(CATEGORIES) + 1)],
        allow_blank=True
    )
    if new_category:
        expenses[n]["category"] = CATEGORIES[int(new_category) - 1]

    print("Expense updated successfully!")
    # The new amount might push the user over budget, so check again
    check_budget_warning()


def delete_expense():
    """Remove one expense after the user confirms."""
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
    """Write the expenses to expenses.csv and the budget to budget.txt."""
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
        with open(BUDGET_PATH, "w", encoding="utf-8") as file:
            file.write(str(monthly_budget))
        print("Data saved successfully!")
    except OSError as error:
        print("Could not save:", error)


def load_budget():
    """Read the saved budget from budget.txt, if the file exists."""
    global monthly_budget
    if not os.path.exists(BUDGET_PATH):
        return

    try:
        with open(BUDGET_PATH, "r", encoding="utf-8") as file:
            value = float(file.read().strip())
        if math.isfinite(value) and value >= 0:
            monthly_budget = value
        else:
            print("Warning: Saved budget was invalid, ignoring it")
    except (OSError, ValueError):
        print("Could not read saved budget, starting at 0")


def load_data():
    """Read the saved budget and expenses. Bad rows are skipped with a warning."""
    load_budget()

    # On the first run there is no file yet, so we just start empty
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
                    # Skip rows with bad numbers, empty descriptions or unknown categories
                    if (not math.isfinite(amount) or amount <= 0
                            or not description.strip()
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


# ---------- View and search (Kanye) ----------

def view_expenses():
    """Print all expenses in a table with row numbers and a total."""
    if not expenses:
        print("No expenses yet")
        return

    print("\n========== EXPENSE LIST ==========")
    print(f"{'No.':<5}{'Description':<22}{'Amount':<12}{'Category'}")
    print("-" * 60)
    total = 0
    for i, expense in enumerate(expenses, 1):
        # Cut long descriptions short so the columns stay lined up
        description = expense["description"]
        if len(description) > 20:
            description = description[:17] + "..."
        print(
            f"{i:<5}"
            f"{description:<22}"
            f"{expense['amount']:<12.2f}"
            f"{expense['category']}"
        )
        total += expense["amount"]

    print("-" * 60)
    print(f"Total Expenses: {total:.2f}")


def search_by_category():
    """Show every expense in one category, plus the subtotal for it."""
    print("\nCategories:")
    for i, category in enumerate(CATEGORIES, 1):
        print(f"{i}. {category}")

    pick = int(get_valid_choice(
        "Category number: ",
        [str(i) for i in range(1, len(CATEGORIES) + 1)]
    ))
    category = CATEGORIES[pick - 1]

    # Keep only the expenses that match the chosen category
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


# ---------- Budget and summary (Daniel) ----------

def set_budget():
    """Ask for the monthly budget and store it."""
    global monthly_budget
    monthly_budget = get_valid_amount("Monthly budget: ")
    print(f"Budget set to {monthly_budget:.2f}")
    # A lower budget might already be passed, so check right away
    check_budget_warning()


def show_summary():
    """Show spending per category, what is left, and the percent of budget used."""
    if monthly_budget == 0:
        print("Set a budget first (option 6)")
        return

    # Dictionary of totals, one entry per category, all starting at zero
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
    """Print a warning at 80% of the budget and again once it is passed."""
    if monthly_budget == 0:
        return

    spent = sum(expense["amount"] for expense in expenses)
    percent = (spent / monthly_budget) * 100
    if percent >= 100:
        print("WARNING: You have passed your budget!")
    elif percent >= 80:
        print("WARNING: You have used 80% of your budget")


# Only run the program when this file is run directly
if __name__ == "__main__":
    main()

