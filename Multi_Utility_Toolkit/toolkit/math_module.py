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

    print("\n1. Rectangle")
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

        print("\nMathematical Operations:")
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
