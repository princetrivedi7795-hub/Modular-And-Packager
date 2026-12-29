from pathlib import Path

# Main project folder
project = Path("Multi_Utility_Toolkit")
toolkit = project / "toolkit"

toolkit.mkdir(parents=True, exist_ok=True)

# -----------------------------------x
# 1. MAIN.PY
# -----------------------------------

files = {

"main.py": '''
from toolkit import datetime_module
from toolkit import math_module
from toolkit import random_module
from toolkit import uuid_module
from toolkit import file_module


def show_menu():

    print("\\n===================================")
    print("Welcome to Multi-Utility Toolkit")
    print("===================================")
    print("1. Datetime and Time Operations")
    print("2. Mathematical Operations")
    print("3. Random Data Generation")
    print("4. Generate Unique Identifiers (UUID)")
    print("5. File Operations (Custom Module)")
    print("6. Explore Module Attributes (dir())")
    print("7. Exit")
    print("===================================")


def explore_modules():

    modules = {
        "1": datetime_module,
        "2": math_module,
        "3": random_module,
        "4": uuid_module,
        "5": file_module
    }

    print("\\n1. Datetime Module")
    print("2. Math Module")
    print("3. Random Module")
    print("4. UUID Module")
    print("5. File Operations Module")

    choice = input("Choose a module: ")

    if choice in modules:
        print("\\nAvailable Attributes:")
        print(dir(modules[choice]))
    else:
        print("Invalid choice.")


def main():

    while True:

        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            datetime_module.datetime_menu()

        elif choice == "2":
            math_module.math_menu()

        elif choice == "3":
            random_module.random_menu()

        elif choice == "4":
            print("Generated UUID:", uuid_module.generate_uuid())

        elif choice == "5":
            file_module.file_menu()

        elif choice == "6":
            explore_modules()

        elif choice == "7":
            print("Thank you for using Multi-Utility Toolkit!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
''',

# -----------------------------------
# 2. PACKAGE INITIALIZATION
# -----------------------------------

"toolkit/__init__.py": '''
"""Multi-Utility Toolkit Package."""

''',

# -----------------------------------
# 3. DATETIME MODULE
# -----------------------------------

"toolkit/datetime_module.py": '''
from datetime import datetime
import time


def display_current_datetime():

    now = datetime.now()

    print("Current Date and Time:",
          now.strftime("%Y-%m-%d %H:%M:%S"))


def calculate_date_difference():

    try:

        date1 = datetime.strptime(
            input("Enter first date (YYYY-MM-DD): "),
            "%Y-%m-%d"
        )

        date2 = datetime.strptime(
            input("Enter second date (YYYY-MM-DD): "),
            "%Y-%m-%d"
        )

        difference = abs((date2 - date1).days)

        print("Difference:", difference, "days")

    except ValueError:
        print("Invalid date format.")


def format_datetime():

    now = datetime.now()

    print("Current Date:", now.strftime("%d-%m-%Y"))
    print("Current Time:", now.strftime("%I:%M:%S %p"))

    custom_format = input(
        "Enter custom format (or press Enter to skip): "
    )

    if custom_format:
        try:
            print("Custom Date:",
                  now.strftime(custom_format))
        except ValueError:
            print("Invalid format.")


def stopwatch():

    input("Press Enter to start...")
    start = time.perf_counter()

    input("Press Enter to stop...")
    end = time.perf_counter()

    print("Elapsed Time:",
          round(end - start, 2), "seconds")


def countdown_timer():

    try:

        seconds = int(input("Enter countdown seconds: "))

        if seconds < 0:
            print("Enter a positive value.")
            return

        while seconds > 0:

            print(seconds)
            time.sleep(1)
            seconds -= 1

        print("Time is up!")

    except ValueError:
        print("Invalid number.")


def datetime_menu():

    while True:

        print("\\nDatetime and Time Operations:")
        print("1. Display Current Date and Time")
        print("2. Calculate Date Difference")
        print("3. Custom Date Formatting")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_current_datetime()

        elif choice == "2":
            calculate_date_difference()

        elif choice == "3":
            format_datetime()

        elif choice == "4":
            stopwatch()

        elif choice == "5":
            countdown_timer()

        elif choice == "6":
            break

        else:
            print("Invalid choice.")
''',

# -----------------------------------
# 4. MATHEMATICAL MODULE
# -----------------------------------

"toolkit/math_module.py": '''
import math


def basic_arithmetic():

    try:

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        print("Addition:", a + b)
        print("Subtraction:", a - b)
        print("Multiplication:", a * b)

        if b != 0:
            print("Division:", a / b)
        else:
            print("Division by zero is not possible.")

    except ValueError:
        print("Enter valid numbers.")


def factorial():

    try:

        number = int(input("Enter a number: "))

        if number < 0:
            print("Negative factorial is not defined.")
        else:
            print("Factorial:", math.factorial(number))

    except ValueError:
        print("Enter a whole number.")


def compound_interest():

    try:

        principal = float(input("Enter principal amount: "))
        rate = float(input("Enter rate of interest (%): "))
        years = float(input("Enter time in years: "))

        if principal < 0 or rate < 0 or years < 0:
            print("Values cannot be negative.")
            return

        amount = principal * (1 + rate / 100) ** years
        interest = amount - principal

        print("Compound Interest:", round(interest, 2))
        print("Total Amount:", round(amount, 2))

    except ValueError:
        print("Enter valid numbers.")


def trigonometric_calculations():

    try:

        angle = float(input("Enter angle in degrees: "))
        radians = math.radians(angle)

        print("Sin:", round(math.sin(radians), 4))
        print("Cos:", round(math.cos(radians), 4))
        print("Tan:", round(math.tan(radians), 4))

    except ValueError:
        print("Invalid angle.")


def logarithm_calculations():

    try:

        number = float(input("Enter a positive number: "))

        if number <= 0:
            print("Number must be positive.")
            return

        print("Natural Log:", round(math.log(number), 4))
        print("Base 10 Log:", round(math.log10(number), 4))

    except ValueError:
        print("Invalid number.")


def area_of_shapes():

    print("\\n1. Rectangle")
    print("2. Circle")
    print("3. Triangle")

    choice = input("Choose a shape: ")

    try:

        if choice == "1":

            length = float(input("Enter length: "))
            width = float(input("Enter width: "))

            print("Rectangle Area:", length * width)

        elif choice == "2":

            radius = float(input("Enter radius: "))

            print("Circle Area:",
                  round(math.pi * radius ** 2, 2))

        elif choice == "3":

            base = float(input("Enter base: "))
            height = float(input("Enter height: "))

            print("Triangle Area:", 0.5 * base * height)

        else:
            print("Invalid choice.")

    except ValueError:
        print("Enter valid numbers.")


def math_menu():

    while True:

        print("\\nMathematical Operations:")
        print("1. Basic Arithmetic")
        print("2. Calculate Factorial")
        print("3. Compound Interest")
        print("4. Trigonometric Calculations")
        print("5. Area of Geometric Shapes")
        print("6. Logarithm Calculations")
        print("7. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            basic_arithmetic()

        elif choice == "2":
            factorial()

        elif choice == "3":
            compound_interest()

        elif choice == "4":
            trigonometric_calculations()

        elif choice == "5":
            area_of_shapes()

        elif choice == "6":
            logarithm_calculations()

        elif choice == "7":
            break

        else:
            print("Invalid choice.")
''',

# -----------------------------------
# 5. RANDOM MODULE
# -----------------------------------

"toolkit/random_module.py": '''
import random
import string


def generate_random_number():

    try:

        start = int(input("Enter starting number: "))
        end = int(input("Enter ending number: "))

        if start > end:
            print("Invalid range.")
            return

        print("Random Number:", random.randint(start, end))

    except ValueError:
        print("Enter valid numbers.")


def generate_random_list():

    try:

        count = int(input("Enter list size: "))
        start = int(input("Enter starting number: "))
        end = int(input("Enter ending number: "))

        if count < 0 or start > end:
            print("Invalid values.")
            return

        numbers = [
            random.randint(start, end)
            for _ in range(count)
        ]

        print("Random List:", numbers)

    except ValueError:
        print("Invalid input.")


def generate_password():

    try:

        length = int(input("Enter password length: "))

        if length <= 0:
            print("Invalid length.")
            return

        characters = (
            string.ascii_letters +
            string.digits +
            "!@#$%&*"
        )

        password = "".join(
            random.choice(characters)
            for _ in range(length)
        )

        print("Generated Password:", password)

    except ValueError:
        print("Enter a valid length.")


def random_sampling():

    data = input(
        "Enter dataset values separated by commas: "
    ).split(",")

    data = [x.strip() for x in data if x.strip()]

    if not data:
        print("Dataset is empty.")
        return

    try:

        size = int(input("Enter sample size: "))

        if size < 0 or size > len(data):
            print("Invalid sample size.")
            return

        print("Random Sample:", random.sample(data, size))

    except ValueError:
        print("Invalid input.")


def generate_otp():

    try:

        length = int(input("Enter OTP length: "))

        if length <= 0:
            print("Invalid length.")
            return

        otp = "".join(
            random.choice(string.digits)
            for _ in range(length)
        )

        print("Generated OTP:", otp)

    except ValueError:
        print("Invalid input.")


def dice_game():

    print("\\nRandom Dice Game")

    player = random.randint(1, 6)
    computer = random.randint(1, 6)

    print("Your Dice:", player)
    print("Computer Dice:", computer)

    if player > computer:
        print("You Win!")

    elif player < computer:
        print("Computer Wins!")

    else:
        print("It is a Draw!")


def random_menu():

    while True:

        print("\\nRandom Data Generation:")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Generate Random Password")
        print("4. Random Dataset Sampling")
        print("5. Generate Random OTP")
        print("6. Random Dice Game")
        print("7. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            generate_random_number()

        elif choice == "2":
            generate_random_list()

        elif choice == "3":
            generate_password()

        elif choice == "4":
            random_sampling()

        elif choice == "5":
            generate_otp()

        elif choice == "6":
            dice_game()

        elif choice == "7":
            break

        else:
            print("Invalid choice.")
''',

# -----------------------------------
# 6. UUID MODULE
# -----------------------------------

"toolkit/uuid_module.py": '''
import uuid


def generate_uuid():

    unique_id = uuid.uuid4()

    return str(unique_id)
''',

# -----------------------------------
# 7. FILE OPERATIONS MODULE
# -----------------------------------

"toolkit/file_module.py": '''
from pathlib import Path


def create_file(filename):

    path = Path(filename)

    try:
        path.touch(exist_ok=False)
        print("File created successfully!")

    except FileExistsError:
        print("File already exists.")

    except OSError as error:
        print("File error:", error)


def write_file(filename):

    path = Path(filename)
    data = input("Enter data to write: ")

    try:
        path.write_text(data, encoding="utf-8")
        print("Data written successfully!")

    except OSError as error:
        print("File error:", error)


def read_file(filename):

    path = Path(filename)

    try:

        if not path.exists():
            print("File does not exist.")
            return

        print("\\nFile Content:")
        print(path.read_text(encoding="utf-8"))

    except OSError as error:
        print("File error:", error)


def append_file(filename):

    path = Path(filename)
    data = input("Enter data to append: ")

    try:

        with path.open("a", encoding="utf-8") as file:
            file.write(data + "\\n")

        print("Data appended successfully!")

    except OSError as error:
        print("File error:", error)


def update_file(filename):

    path = Path(filename)

    if not path.exists():
        print("File does not exist.")
        return

    old_text = input("Enter text to find: ")
    new_text = input("Enter replacement text: ")

    try:

        content = path.read_text(encoding="utf-8")

        if old_text not in content:
            print("Text not found.")
            return

        content = content.replace(old_text, new_text)

        path.write_text(content, encoding="utf-8")

        print("File updated successfully!")

    except OSError as error:
        print("File error:", error)


def file_menu():

    while True:

        print("\\nFile Operations:")
        print("1. Create a New File")
        print("2. Write to a File")
        print("3. Read from a File")
        print("4. Append to a File")
        print("5. Update Text in a File")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "6":
            break

        elif choice in ["1", "2", "3", "4", "5"]:

            filename = input("Enter file name: ").strip()

            if not filename:
                print("File name cannot be empty.")
                continue

            if choice == "1":
                create_file(filename)

            elif choice == "2":
                write_file(filename)

            elif choice == "3":
                read_file(filename)

            elif choice == "4":
                append_file(filename)

            elif choice == "5":
                update_file(filename)

        else:
            print("Invalid choice.")
'''
}


# Create all Python files
for filename, content in files.items():

    path = project / filename
    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text(content.strip() + "\n", encoding="utf-8")

    print("Created:", filename)