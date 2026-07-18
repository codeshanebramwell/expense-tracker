# This list will hold all our Expense objects while the program is running.
# Note: since it's not saved to a file or database, it resets every time you restart the program.
expenses = []


class Expense:
    # The __init__ method runs automatically whenever we create a new Expense object.
    # "self" refers to the specific object being created, so self.name means
    # "this particular expense's name".
    def __init__(self, name, cost, category):
        self.name = name
        self.cost = cost
        self.category = category


def add_expense():
    # We're creating a new Expense object using values typed in by the user.
    # float(...) converts the cost input (a string) into a number we can do math with.
    # .lower() makes the text lowercase so "Coffee" and "coffee" are treated the same later.
    expense = Expense(
        input("Add your expense: ").lower(),
        float(input("cost: ")),
        input("category: ").lower()
    )

    # .append() adds the new expense object to the end of our expenses list
    expenses.append(expense)


def view_expenses():
    total_expenses = 0  # we'll add up every expense's cost into this variable

    # Loop through each Expense object currently stored in the list
    for expense in expenses:
        # Since expense is an object, we access its data using dot notation
        print(expense.name, expense.cost, expense.category)
        total_expenses += expense.cost  # keep a running total as we go

    print(f"total: {total_expenses}")


def remove_expense():
    # Ask the user to type the name of the expense they want removed
    expense_gone = input("Which expense would you like to remove?: ").lower()

    # Go through the list one expense at a time, checking for a name match
    for expense in expenses:
        if expense.name == expense_gone:
            expenses.remove(expense)  # delete this object from the list
            # break stops the loop immediately once we've found and removed a match.
            # Without this, we'd keep looping through a list we just modified,
            # which can cause bugs.
            break

    # Show the updated list either way, so the user can confirm what happened
    view_expenses()


# This is the main menu loop. It keeps running over and over, showing the menu
# again each time, until the user picks "4" to exit.
while True:
    run_program = input(
        "What would you like to do? (1. Add Expense 2. View Expenses 3. Remove Expenses 4. Exit.): "
    ).lower()

    if run_program == "1":
        add_expense()
        view_expenses()
    elif run_program == "2":
        view_expenses()
    elif run_program == "3":
        remove_expense()
    elif run_program == "4":
        print("Goodbye!")
        break  # break exits the while loop entirely, which ends the program
    else:
        # Handles any input that isn't 1-4, so the program doesn't crash on typos
        print("Invalid entry")
