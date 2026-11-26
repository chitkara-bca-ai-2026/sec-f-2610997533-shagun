
def append_entry():

    entry = input("Enter log entry: ")

    with open("daily_log.txt", "a") as file:

        file.write(entry + "\n")

    print("[SUCCESS] New entry logged to 'daily_log.txt'.")


def display_log():

    with open("daily_log.txt", "r") as file:

        entries = file.readlines()

    print("\n========== DAILY LOG BOOK ==========")

    for i in range(len(entries)):

        print("[", str(i + 1).zfill(2), "]", entries[i].strip())

    print("\nTotal Logged Entries:", len(entries))

    print("====================================")


with open("daily_log.txt", "a") as file:

    if file.tell() == 0:

        file.write("[01] 09:00 AM - System server startup verified.\n")
        file.write("[02] 10:15 AM - Morning attendance synchronized.\n")
        file.write("[03] 02:15 PM - Network security patch applied.\n")


while True:

    print("\n===================================")
    print("          OFFICE DAILY LOG BOOK")
    print("===================================")

    print("\nSelect an operation:")
    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":

        append_entry()

    elif choice == "2":

        display_log()

    elif choice == "3":

        print("\nThank you for using the Daily Log Book. Goodbye!")

        break

    else:

        print("\nInvalid Choice! Please enter a number between 1 and 3.")
