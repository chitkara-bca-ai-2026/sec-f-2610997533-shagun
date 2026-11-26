
def search_keyword(filename, keyword):

    with open(filename, "r") as file:

        lines = file.readlines()

    count = 0

    print("\n--- Search Results for:", keyword, "---")

    for i, line in enumerate(lines, start=1):

        if keyword.lower() in line.lower():

            print("Line", i, ":", line.strip())

            count += line.lower().count(keyword.lower())

    print("\n[FOUND] Total occurrences of", keyword, ":", count)


def display_document(filename):

    with open(filename, "r") as file:

        lines = file.readlines()

    print("\n----- Full Report Document -----")

    for i, line in enumerate(lines, start=1):

        print(i, "|", line.strip())


while True:

    print("\n===================================")
    print("        KEYWORD SEARCH UTILITY")
    print("===================================")

    print("\nSelect an operation:")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":

        keyword = input("Enter keyword to search: ")

        try:

            search_keyword("report.txt", keyword)

        except FileNotFoundError:

            print("\nError! Report file not found.")

    elif choice == "2":

        try:

            display_document("report.txt")

        except FileNotFoundError:

            print("\nError! Report file not found.")

    elif choice == "3":

        print("\nThank you for using Keyword Search Utility. Goodbye!")

        break

    else:

        print("\nInvalid Choice! Please enter a number between 1 and 3.")
