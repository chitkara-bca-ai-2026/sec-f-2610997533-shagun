
books = [
    ("Python Crash Course", "Eric Matthes", "2019", "Programming"),
    ("Automate the Boring Stuff", "Al Sweigart", "2020", "Programming"),
    ("Artificial Intelligence: A Modern Approach", "Stuart Russell", "2021", "AI"),
    ("Clean Code", "Robert C. Martin", "2008", "Software Engineering")
]

library_categories = set()

for book in books:
    library_categories.add(book[3])

student_wishlist = {"AI", "Cloud Computing", "Robotics", "Cybersecurity"}

while True:

    print("\n========== LIBRARY BOOK & CATEGORY MANAGER ==========")
    print("1. View Cataloged Books")
    print("2. Add New Book Record")
    print("3. View Unique Library Categories")
    print("4. Add Category to Student Wishlist")
    print("5. Run Category Gap Analysis")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":

        print("\n--- Current Library Catalog ---")

        for book in books:
            title, author, year, category = book

            print("Title:", title)
            print("Author:", author)
            print("Year:", year)
            print("Category:", category)
            print("--------------------------")

        print("Total Books:", len(books))

    elif choice == "2":

        print("\n--- Add New Book Record ---")

        title = input("Enter book title: ")
        author = input("Enter author name: ")
        year = input("Enter publication year: ")
        category = input("Enter category: ")

        if title != "" and author != "" and year != "" and category != "":

            new_book = (title, author, year, category)

            books.append(new_book)
            library_categories.add(category)

            print("\n[SUCCESS] Book added successfully!")
            print("[INFO] Category set updated:", category)

        else:
            print("Please enter all book details.")

    elif choice == "3":

        print("\n--- Unique Categories Available in Library ---")

        for category in sorted(library_categories):
            print("-", category)

        print("Total Unique Genres:", len(library_categories))

    elif choice == "4":

        print("\n--- Add to Student Wishlist ---")

        category = input("Enter requested category: ")

        if category != "":
            student_wishlist.add(category)
            print("[SUCCESS]", category, "added to student wishlist.")
        else:
            print("Please enter a category.")

    elif choice == "5":

        print("\n========== CATEGORY GAP ANALYSIS ==========")

        print("Library Holdings Set:", library_categories)
        print("Student Wishlist Set:", student_wishlist)

        already_in_stock = student_wishlist & library_categories

        purchase_order = student_wishlist - library_categories

        full_coverage = student_wishlist | library_categories

        print("\n1. Already in Stock (Intersection &):")
        print(sorted(already_in_stock))

        print("\n2. Purchase Order Needed (Difference -):")
        print(sorted(purchase_order))

        print("\n3. Full Combined Genre Coverage (Union |):")
        print(sorted(full_coverage))

        print("============================================")

    elif choice == "6":

        print("\nThank you for using the Library Manager. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please enter a number between 1 and 6.")
