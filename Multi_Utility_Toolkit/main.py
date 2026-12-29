from toolkit import datetime_module
from toolkit import math_module
from toolkit import random_module
from toolkit import uuid_module
from toolkit import file_module


def show_menu():

    print("\n===================================")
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

    print("\n1. Datetime Module")
    print("2. Math Module")
    print("3. Random Module")
    print("4. UUID Module")
    print("5. File Operations Module")

    choice = input("Choose a module: ")

    if choice in modules:
        print("\nAvailable Attributes:")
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
