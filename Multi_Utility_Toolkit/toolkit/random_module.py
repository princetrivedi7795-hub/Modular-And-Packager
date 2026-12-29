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

    print("\nRandom Dice Game")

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

        print("\nRandom Data Generation:")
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
