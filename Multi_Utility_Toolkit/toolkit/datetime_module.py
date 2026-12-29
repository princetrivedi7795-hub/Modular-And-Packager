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

        print("\nDatetime and Time Operations:")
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
