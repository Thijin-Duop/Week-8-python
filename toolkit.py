
# ============================================
# PERSONAL MINI-TOOLKIT
# PLP PYTHON WEEK 8 FINAL PROJECT
# ============================================

# --------------------------------------------
# TOOL 1: SMART CALCULATOR
# Allows users to perform basic calculations.
# --------------------------------------------

def smart_calculator():

    print("\n========== SMART CALCULATOR ==========")

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        print("\nChoose an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")

        operation = input("Enter your choice (1-4): ")

        if operation == "1":
            result = num1 + num2
            print(f"\nResult: {num1} + {num2} = {result}")

        elif operation == "2":
            result = num1 - num2
            print(f"\nResult: {num1} - {num2} = {result}")

        elif operation == "3":
            result = num1 * num2
            print(f"\nResult: {num1} * {num2} = {result}")

        elif operation == "4":
            if num2 == 0:
                print("Sorry! You cannot divide by zero.")
            else:
                result = num1 / num2
                print(f"\nResult: {num1} / {num2} = {result}")

        else:
            print("Invalid operation. Please choose between 1 and 4.")

    except ValueError:
        print("Invalid input! Please enter valid numbers.")

    print("\nThank you for using the Smart Calculator!")


# --------------------------------------------
# TOOL 2: TO-DO LIST MANAGER
# Allows users to add, view and remove tasks.
# --------------------------------------------

def todo_manager():

    tasks = []

    while True:

        print("\n========== TO-DO LIST MANAGER ==========")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Remove a task")
        print("4. Return to main menu")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":

            task = input("Enter your new task: ").strip()

            if task:
                tasks.append(task)
                print(f"Success! '{task}' has been added.")
            else:
                print("Task cannot be empty.")

        elif choice == "2":

            if len(tasks) == 0:
                print("Your to-do list is currently empty.")

            else:
                print("\nYOUR TASKS:")

                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

        elif choice == "3":

            if len(tasks) == 0:
                print("There are no tasks to remove.")

            else:
                print("\nYOUR TASKS:")

                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

                try:
                    task_number = int(input("Enter the task number to remove: "))

                    if 1 <= task_number <= len(tasks):
                        removed_task = tasks.pop(task_number - 1)
                        print(f"'{removed_task}' has been removed.")

                    else:
                        print("Invalid task number.")

                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "4":
            print("Returning to the main menu...")
            break

        else:
            print("Invalid choice! Please select between 1 and 4.")


# --------------------------------------------
# TOOL 3: NUMBER GUESSING GAME
# Users guess a secret number until they win.
# --------------------------------------------

def number_guessing_game():

    secret_number = 7
    attempts = 0

    print("\n========== NUMBER GUESSING GAME ==========")
    print("I have selected a number between 1 and 10.")
    print("Can you guess the correct number?")

    while True:

        try:
            guess = int(input("\nEnter your guess: "))
            attempts += 1

            if guess < 1 or guess > 10:
                print("Please choose a number between 1 and 10.")

            elif guess < secret_number:
                print("Too low! Try a higher number.")

            elif guess > secret_number:
                print("Too high! Try a lower number.")

            else:
                print(f"\nCongratulations! You guessed it!")
                print(f"The secret number was {secret_number}.")
                print(f"You succeeded in {attempts} attempts!")
                break

        except ValueError:
            print("Please enter a whole number.")


# --------------------------------------------
# MAIN MENU
# Keeps the program running until the user quits.
# --------------------------------------------

def main():

    print("\n========================================")
    print("       WELCOME TO PERSONAL MINI-TOOLKIT")
    print("========================================")
    print("Your everyday tools, all in one place!")

    while True:

        print("\n============== MAIN MENU ==============")
        print("1. Smart Calculator")
        print("2. To-Do List Manager")
        print("3. Number Guessing Game")
        print("4. Quit")
        print("=======================================")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            smart_calculator()

        elif choice == "2":
            todo_manager()

        elif choice == "3":
            number_guessing_game()

        elif choice == "4":
            print("\nThank you for using Personal Mini-Toolkit!")
            print("Keep learning, keep building and keep growing!")
            print("Goodbye!")
            break

        else:
            print(f"\nSorry! '{choice}' is not a valid option.")
            print("Please choose a number between 1 and 4.")


# Start the program
if __name__ == "__main__":
    main()
