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

        print("\nFile Content:")
        print(path.read_text(encoding="utf-8"))

    except OSError as error:
        print("File error:", error)


def append_file(filename):

    path = Path(filename)
    data = input("Enter data to append: ")

    try:

        with path.open("a", encoding="utf-8") as file:
            file.write(data + "\n")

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

        print("\nFile Operations:")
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
