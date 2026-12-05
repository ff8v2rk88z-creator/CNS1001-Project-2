Student Budget Tracker
Daniel Leung- 2202934
Kanye Taylor- 2405440 
Mourique Ritchie- 2605043
Marquis Forrest- 2602941
The University of Technology, Jamaica
School of Computing and Information Technology
Course code: CNS1001 Contemporary Programming
Lecturer Name - Wayne Thompson
December, 2026










Link to Presentation: https://drive.google.com/file/d/1QXd1akFc87ZWjqDmNT5wjkG-PuOjmbxu/view?usp=drivesdk
c. Problem Statement
Many students get a small allowance or income for the month and run out before the month ends, without knowing where the money went. Small daily costs like lunch, transport, data and printing add up quickly and are easy to forget.
Our program solves this by letting a student record each expense, set a monthly budget, and see how much has been spent in each category and how much is left. It also warns the student when they have used 80% of the budget and when they have passed it.
We chose this problem because every university student deals with it, so it is easy to understand and easy to test. The intended user is a university student managing a small monthly allowance.
d. Program Description
The Student Budget Tracker is a text-based Python program that runs in the terminal. The user picks options from a numbered menu.
Main features
Add an expense (description, amount and category)
View all expenses in a table with a running total
Edit an expense (leave a field blank to keep the old value)
Delete an expense (with a yes or no confirmation)
Search expenses by category, with a subtotal
Set a monthly budget
Show a summary: spending per category, total spent, remaining budget and percentage used
Budget warnings at 80% and at 100% of the budget
Save and load data automatically between runs (expenses in expenses.csv, budget in budget.txt)
Overall flow
The program starts and main() calls load_data(), which loads the saved budget and expenses if the files exist. On the first run it starts empty.
The menu is shown and the user enters a number from 1 to 9.
The program runs the matching function, then returns to the menu.
This repeats until the user chooses option 9. Option 9 saves the data and ends the program. Pressing Ctrl+C also saves before exiting.
e. Programming Concepts Used
Functions. The program has a main() function and 14 other user-defined functions: get_valid_amount, get_valid_choice, show_menu, add_expense, edit_expense, delete_expense, save_data, load_budget, load_data, view_expenses, search_by_category, set_budget, show_summary and check_budget_warning. Each member wrote their own functions (see the contribution report). Some functions take parameters and return values, for example get_valid_amount(prompt, allow_blank) returns a valid number.
Loops. The main menu runs inside a while True loop that only stops when the user chooses option 9. The validation functions also use while True loops that keep asking until the input is valid. for loops are used to print the expense table, to total amounts per category and to write rows to the file.
Conditionals. if, elif and else are used to run the correct function for each menu choice, to stop when there is nothing to edit or delete, and in check_budget_warning to decide between the 100% warning and the 80% warning.
Lists and dictionaries. The expenses are stored in a list. Each expense is a dictionary with the keys description, amount and category. The list of categories is also a list. In show_summary, a dictionary holds the total for each category.
Input validation. Every input is checked before it is used:
Menu and category choices must be one of the allowed options (get_valid_choice). Input is trimmed and made lowercase, so Y works the same as y.
Amounts and the budget must be numbers greater than zero (get_valid_amount). The words nan and inf are rejected too, since Python's float() accepts them.
The description cannot be empty.
Edit and delete only accept row numbers that exist.
The delete confirmation only accepts y or n.
Try and except. get_valid_amount uses try and except to catch a ValueError when the user types something that is not a number. File saving and loading use try and except to catch OSError, and each row loaded from the file is wrapped so one bad row is skipped with a warning instead of crashing the program. The main loop also catches KeyboardInterrupt and EOFError so the data is saved if the program is interrupted.
File handling. Expenses are saved to expenses.csv using Python's csv module, and the monthly budget is saved to budget.txt. Both are loaded when the program starts. File paths are built with os.path from the script's own folder, so no path is hard-coded. When loading, invalid rows (bad amount, empty description or unknown category) are skipped with a warning.
f. How to Run the Program
Python version: Python 3.12.x. Install Python 3 from python.org.
Download and unzip the project folder, or clone the GitHub repository: [https://github.com/ff8v2rk88z-creator/CNS1001-Project-2].
Open a terminal in the project folder (in VS Code, use Terminal then New Terminal).
Run the program
g. Required Libraries
We did not use any outside libraries, so there are no requirements.txt. The program only uses modules that come with Python:
Module
Why we used it
csv
To read and write the expenses file
math
To use math.isfinite() so that nan and inf are rejected as amounts
os
To build the file paths from the script's folder and to check if a file exists

h. Sample Inputs and Outputs
Sample 1: setting a budget and adding an expense
Choose 1-9: 6
Monthly budget: 1000
Budget set to 1000.00

Choose 1-9: 1
Enter description: Lunch
Amount: 850

Categories:
1. Food
2. Transport
3. Data/Airtime
4. School
5. Other
Category number: 1
Expense added successfully!
WARNING: You have used 80% of your budget
Sample 2: viewing the summary
Choose 1-9: 7

========== EXPENSE SUMMARY ==========
Food: 850.00
Transport: 0.00
Data/Airtime: 0.00
School: 0.00
Other: 0.00
-------------------------------------
Monthly Budget: 1000.00
Total Spent: 850.00
Remaining Budget: 150.00
Budget Used: 85.00%
WARNING: You have used 80% of your budget
Sample 3: invalid input
Choose 1-9: abc
Invalid choice. Options: 1, 2, 3, 4, 5, 6, 7, 8, 9

i. Manual Testing and Validation
All tests were done by running the program and typing the inputs shown.
Test Case
Input
Expected Output
Actual Output
Result
1. Valid menu choice
2 (view expenses, list empty)
Shows that there are no expenses
No expenses yet
Pass
2. Invalid menu choice
abc
Error message, menu asks again
Invalid choice. Options: 1, 2, 3, 4, 5, 6, 7, 8, 9
Pass
3. Invalid amount (negative)
Add expense, amount -3
Rejected, asks for the amount again
Amount must be greater than zero
Pass
4. Invalid budget (nan)
Set budget, nan
Rejected, asks again
Please enter a valid number
Pass
5. Empty input (description)
Add expense, press Enter with nothing typed
Rejected, asks again
Description cannot be empty
Pass
6. Boundary value (exactly 80%)
Budget 1000, expense 800
80% warning appears
WARNING: You have used 80% of your budget
Pass
7. Delete with no expenses
4 on an empty list
Message instead of a crash
Nothing to delete
Pass
8. Summary before a budget is set
7 with no budget
Asks the user to set a budget first
Set a budget first (option 6)
Pass
9. Invalid category number
Category 9
Rejected, lists the valid options
Invalid choice. Options: 1, 2, 3, 4, 5
Pass
10. Saved data reloads
Set budget 1000, add Lunch 850, exit, run again, choose 7
Budget and expense are still there
Summary showed Food 850.00, remaining 150.00, 85.00% used
Pass

Tests 2, 3, 4, 5 and 9 use invalid input. Tests 5 and 6 are the empty and boundary cases.
j. Challenges and Lessons Learned
Challenge 1: bad numbers getting past validation. We found that Python's float accepts the words nan and inf, so typing nan as an amount passed our "greater than zero" check and would have broken the totals. We fixed it by adding a math.isfinite check in get_valid_amount and when loading rows from the file. We learned that checking only for text and negative numbers is not enough, and that testing odd inputs finds problems normal use never shows.
Challenge 2: keeping the budget between runs. At first only the expenses were saved, so the budget went back to zero every time the program started. We solved it by saving the budget to budget.txt and loading it with a new load_budget function. We learned that anything the user would expect to still be there next time has to be saved, not only the main data.
Challenge 3: all group Members were not able to make edits and commits to the GitHub because of account and technical issues, Daniel Leung updated all the commits and edits for all the members 
k. AI Assistance Disclosure and References
Tool used: Claude (by Anthropic).

How we used it and what we asked:
Planning: we asked for a project idea and a way to split the work between three people, and for explanations of how GitHub works. The Student Budget Tracker idea and the feature split came from this.
Code comments: Asked the proper way to comment on python codes 
Documentation: Asked if readme should be done as a file or edited in the repository it said both can be done. 
The original program and pseudocode were written by our group.
How we checked the answers: We ran the program after the changes and tested every case in section i. We read through each change so that we can explain it. 
References (outside material used for support):
Python documentation, csv module: https://docs.python.org/3/library/csv.html
Python documentation, math.isfinite: https://docs.python.org/3/library/math.html
Python documentation, os.path: https://docs.python.org/3/library/os.path.html
l. Declaration of Authorship
We declare that this work is our own, that any AI assistance is fully disclosed in this README, and that each of us can explain every part of the submitted code.
Daniel Leung
Mourique Ritchie
Kanye Taylor
Marquis Forrest 

m. Member Contribution Report
Daniel Leung
Features: monthly budget, spending summary, budget warnings
Functions: set_budget, show_summary, check_budget_warning
Documentation: project proposal, this README, presentation planning
Other: created the GitHub repository and attempted to add the group members 
Mourique Ritchie
Features: menu and program flow, adding, editing and deleting expenses, saving and loading data
Functions: main, show_menu, add_expense, edit_expense, delete_expense, save_data, load_budget, load_data
Other: put the group's functions together into the final program
Kanye Taylor
Features: input validation, viewing expenses, searching by category
Functions: get_valid_amount, get_valid_choice, view_expenses, search_by_category
Testing: ran the manual test cases and collected the screenshots
Marquis Forrest 
Pseudocode
Function: load_budget  
Testing: Helped each team member with each testing and collected screenshots and added to the repository.
