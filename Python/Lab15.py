
students = {
    "101": {
        "Name": "Aman",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [85, 90, 78]
    },
    "102": {
        "Name": "Riya",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [92, 88, 95]
    },
    "103": {
        "Name": "Karan",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [78, 80, 82]
    }
}

while True:

    print("\n===================================")
    print("   STUDENT INFORMATION SYSTEM")
    print("===================================")

    print("\nSelect an operation:")
    print("1. View All Students")
    print("2. Search Student by Roll Number")
    print("3. Register New Student")
    print("4. Update Student Details")
    print("5. View Academic Performance")
    print("6. Delete Student Record")
    print("7. Exit")

    choice = input("\nEnter your choice (1-7): ")

    if choice == "1":

        print("\n--- Enrolled Student Records ---")

        for roll, details in students.items():

            print("\nRoll No:", roll)
            print("Name:", details["Name"])
            print("Branch:", details["Branch"])
            print("Semester:", details["Semester"])
            print("Marks:", details["Marks"])

        print("\nTotal Enrolled Students:", len(students))

    elif choice == "2":

        roll = input("Enter Roll Number to search: ")

        student = students.get(roll)

        if student is not None:

            print("\n[FOUND] Record Found!")
            print("Name:", student["Name"])
            print("Branch:", student["Branch"])
            print("Semester:", student["Semester"])
            print("Marks:", student["Marks"])

        else:

            print("\nStudent Record Not Found!")

    elif choice == "3":

        print("\n--- Register New Student ---")

        roll = input("Enter Roll Number: ")

        if roll in students:

            print("\n[ERROR] Roll Number Already Exists!")

        else:

            name = input("Enter Student Name: ")
            branch = input("Enter Branch: ")
            semester = input("Enter Semester: ")

            marks = []

            print("\nEnter marks obtained in 3 subjects:")

            for i in range(1, 4):

                mark = int(input("Subject " + str(i) + ": "))
                marks.append(mark)

            students[roll] = {
                "Name": name,
                "Branch": branch,
                "Semester": semester,
                "Marks": marks
            }

            print("\n[SUCCESS] Student Registered Successfully!")

    elif choice == "4":

        roll = input("Enter Roll Number to update: ")

        student = students.get(roll)

        if student is not None:

            print("\nCurrent Details:")
            print("1. Branch:", student["Branch"])
            print("2. Semester:", student["Semester"])

            field = input("\nChoose field to update (1 or 2): ")

            if field == "1":

                new_branch = input("Enter new Branch: ")
                student["Branch"] = new_branch

                print("\n[SUCCESS] Branch Updated!")

            elif field == "2":

                new_semester = input("Enter new Semester: ")
                student["Semester"] = new_semester

                print("\n[SUCCESS] Semester Updated!")

            else:

                print("\nInvalid Update Choice!")

        else:

            print("\nStudent Record Not Found!")

    elif choice == "5":

        roll = input("Enter Roll Number for Academic Performance: ")

        student = students.get(roll)

        if student is not None:

            marks = student["Marks"]

            total = sum(marks)
            average = total / len(marks)

            print("\n===================================")
            print("          ACADEMIC REPORT")
            print("===================================")

            print("Student Name:", student["Name"])
            print("Roll Number:", roll)
            print("Subject Marks:", marks)
            print("Total Marks:", total, "/", len(marks) * 100)
            print("Average Marks:", round(average, 2), "%")

            if average >= 40:
                print("Final Result: PASS")
            else:
                print("Final Result: FAIL")

            print("===================================")

        else:

            print("\nStudent Record Not Found!")

    elif choice == "6":

        roll = input("Enter Roll Number to delete: ")

        student = students.pop(roll, None)

        if student is not None:
            print("\n[SUCCESS] Record Deleted Successfully!")
        else:
            print("\nStudent Record Not Found!")

    elif choice == "7":

        print("\nThank you for using Student Information System.")
        print("Goodbye!")

        break

    else:

        print("\nInvalid Choice! Please enter a number between 1 and 7.")

