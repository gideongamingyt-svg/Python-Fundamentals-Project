
# ==========================================
# PYTHON FUNDAMENTALS INTERACTIVE MENU
# Final Project
# ==========================================

def print_statements():
    while True:
        print("\n===== PRINT STATEMENTS =====")
        print("1. Basic Print")
        print("2. Multiple Print Statements")
        print("3. Print with Variables")
        print("4. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nHello, World!")
        elif choice == "2":
            print("\nWelcome to Python!")
            print("Learning Python is fun!")
        elif choice == "3":
            name = "Student"
            age = 18
            print("Name:", name)
            print("Age:", age)
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")


def variables():
    while True:
        print("\n===== VARIABLES =====")
        print("1. String Variable")
        print("2. Integer Variable")
        print("3. Multiple Variables")
        print("4. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter your name: ")
            print("Your name is:", name)
        elif choice == "2":
            age = int(input("Enter your age: "))
            print("Your age is:", age)
        elif choice == "3":
            name = "John"
            age = 20
            course = "BSIT"
            print("Name:", name)
            print("Age:", age)
            print("Course:", course)
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")


def operators():
    while True:
        print("\n===== OPERATORS =====")
        print("1. Arithmetic Operators")
        print("2. Comparison Operators")
        print("3. Logical Operators")
        print("4. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            print("Addition:", a + b)
            print("Subtraction:", a - b)
            print("Multiplication:", a * b)

            if b != 0:
                print("Division:", a / b)
            else:
                print("Division: Cannot divide by zero.")

        elif choice == "2":
            a = 10
            b = 5
            print("10 > 5:", a > b)
            print("10 < 5:", a < b)
            print("10 == 5:", a == b)

        elif choice == "3":
            age = int(input("Enter your age: "))
            print("Adult:", age >= 18)
            print("Minor:", age < 18)

        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")


def conditionals():
    while True:
        print("\n===== CONDITIONALS =====")
        print("1. Positive or Negative")
        print("2. Even or Odd")
        print("3. Pass or Fail")
        print("4. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            number = float(input("Enter a number: "))

            if number > 0:
                print("Positive number")
            elif number < 0:
                print("Negative number")
            else:
                print("Zero")

        elif choice == "2":
            number = int(input("Enter a number: "))

            if number % 2 == 0:
                print("Even number")
            else:
                print("Odd number")

        elif choice == "3":
            grade = float(input("Enter your grade: "))

            if 0 <= grade <= 100:
                if grade >= 75:
                    print("Congratulations! You passed.")
                else:
                    print("You failed.")
            else:
                print("Invalid grade. Enter 0-100.")

        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")


def loops():
    while True:
        print("\n===== LOOPS =====")
        print("1. For Loop")
        print("2. While Loop")
        print("3. Multiplication Table")
        print("4. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nCounting from 1 to 5:")
            for i in range(1, 6):
                print(i)

        elif choice == "2":
            count = 1
            while count <= 5:
                print(count)
                count += 1

        elif choice == "3":
            number = int(input("Enter a number: "))

            for i in range(1, 11):
                print(number, "x", i, "=", number * i)

        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")


def lists():
    while True:
        print("\n===== LISTS =====")
        print("1. Display a List")
        print("2. Add an Item")
        print("3. Remove an Item")
        print("4. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            fruits = ["Apple", "Banana", "Mango"]
            print("Fruits:", fruits)

        elif choice == "2":
            fruits = ["Apple", "Banana", "Mango"]
            item = input("Enter a fruit to add: ")
            fruits.append(item)
            print("Updated List:", fruits)

        elif choice == "3":
            fruits = ["Apple", "Banana", "Mango"]
            print("Current List:", fruits)
            item = input("Enter a fruit to remove: ")

            if item in fruits:
                fruits.remove(item)
                print("Updated List:", fruits)
            else:
                print("Item not found.")

        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")


def functions():
    while True:
        print("\n===== FUNCTIONS =====")
        print("1. Simple Function")
        print("2. Function with Parameters")
        print("3. Function with Return Value")
        print("4. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            def greet():
                print("Hello! Welcome to Python!")

            greet()

        elif choice == "2":
            def greet_user(name):
                print("Hello,", name)

            name = input("Enter your name: ")
            greet_user(name)

        elif choice == "3":
            def add(a, b):
                return a + b

            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            print("Sum:", add(num1, num2))

        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")


def run_custom_program():
    print("\n===== RUN YOUR OWN PYTHON PROGRAM =====")
    print("Enter your Python code below.")
    print("Type END on a separate line to finish.")
    print("Example: print('Hello, Python!')")

    code_lines = []

    while True:
        line = input(">>> ")

        if line.strip() == "END":
            break

        code_lines.append(line)

    code = "\n".join(code_lines)

    if not code.strip():
        print("No code entered.")
        return

    try:
        exec(compile(code, "<user_program>", "exec"))
    except Exception as error:
        print("Program Error:", error)


def main():
    while True:
        print("\n======================================")
        print("     PYTHON FUNDAMENTALS MENU")
        print("======================================")
        print("1. Print Statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("8. Run Your Own Python Program")
        print("9. Exit")
        print("======================================")

        choice = input("Select an option (1-9): ")

        if choice == "1":
            print_statements()
        elif choice == "2":
            variables()
        elif choice == "3":
            operators()
        elif choice == "4":
            conditionals()
        elif choice == "5":
            loops()
        elif choice == "6":
            lists()
        elif choice == "7":
            functions()
        elif choice == "8":
            run_custom_program()
        elif choice == "9":
            print("\nThank you for using the program!")
            print("Keep learning Python. Goodbye!")
            break
        else:
            print("Invalid selection. Please choose 1-9.")


# Run the program
if __name__ == "__main__":
    main()
