
def get_document_statistics(filename):

    with open(filename, "r") as file:

        content = file.read()

    lines = content.splitlines()

    line_count = len(lines)

    word_count = len(content.split())

    char_count = len(content)

    return line_count, word_count, char_count


def display_document(filename):

    with open(filename, "r") as file:

        lines = file.readlines()

    print("\n----- Document Preview -----")

    for i in range(len(lines)):

        print(i + 1, "|", lines[i].strip())


while True:

    print("\n===================================")
    print("       DOCUMENT STATISTICS TOOL")
    print("===================================")

    print("\nSelect an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":

        filename = "document.txt"

        try:

            line_count, word_count, char_count = get_document_statistics(filename)

            print("\n========== DOCUMENT REPORT ==========")
            print("Target File:", filename)
            print("Total Lines:", line_count)
            print("Total Words:", word_count)
            print("Total Characters:", char_count)
            print("=====================================")

        except FileNotFoundError:

            print("\nError! Document file not found.")

    elif choice == "2":

        filename = "document.txt"

        try:

            display_document(filename)

        except FileNotFoundError:

            print("\nError! Document file not found.")

    elif choice == "3":

        print("\nThank you for using Document Statistics Analyzer. Goodbye!")

        break

    else:

        print("\nInvalid Choice! Please enter a number between 1 and 3.")
