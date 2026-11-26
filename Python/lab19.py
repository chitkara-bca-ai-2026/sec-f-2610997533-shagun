
import os


def write_notes(filename, content):

    with open(filename, "w") as file:

        file.write(content)

    print("[SUCCESS] Notes successfully saved to", filename)


def read_notes(filename):

    if os.path.exists(filename):

        with open(filename, "r") as file:

            content = file.read()

        return content

    else:

        return None


while True:

    print("\n===================================")
    print("     STUDENT NOTES MANAGEMENT SYSTEM")
    print("===================================")

    print("\nSelect an operation:")
    print("1. Write / Save Notes")
    print("2. View Saved Notes")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":

        notes = input("Enter notes to save: ")

        write_notes("notes.txt", notes)

    elif choice == "2":

        content = read_notes("notes.txt")

        if content is not None:

            print("\n----- Notes Content (notes.txt) -----")
            print(content)
            print("-------------------------------------")

        else:

            print("\nNo notes file exists yet.")

    elif choice == "3":

        print("\nThank you for using Student Notes Management System. Goodbye!")

        break

    else:

        print("\nInvalid Choice! Please enter a number between 1 and 3.")
