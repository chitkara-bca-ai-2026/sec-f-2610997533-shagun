
def calculate_results(marks):

    total = sum(marks)
    average = total / len(marks)

    return total, average


def display_student(roll, student):

    marks = student["Marks"]

    total, average = calculate_results(marks)

    print("Roll No:", roll,
          "| Name:", student["Name"],
          "| Marks:", marks,
          "| Total:", total,
          "| Average:", round(average, 2))


def add_student_record(students, roll, name, marks):

    if roll in students:

        print("Student with this Roll Number already exists!")

    else:

        students[roll] = {
            "Name": name,
            "Marks": marks
        }

        print("[SUCCESS] Student", name,
              "(Roll No:", roll, ") added successfully.")


students = {
    "101": {
        "Name": "Aman",
        "Marks": [85, 90, 78]
    },

    "102": {
        "Name": "Riya",
        "Marks": [92, 88, 95]
    },

    "103": {
        "Name": "Karan",
        "Marks": [78, 80, 82]
    }
}


while True:

    print("\n===================================")
    print("       STUDENT RECORDS SYSTEM")
    print("===================================")

    print("\nSelect an operation:")
    print("1. Display All Students")
    print("2. Add New Student")
    print("3. Search Student")
    print("4. Exit")

    choice = input("\nEnter choice (1-4): ")

    if choice == "1":

        print("\n--- All Student Records ---")

        for roll, student in students.items():

            display_student(roll, student)

        print("\nTotal Students:", len(students))

    elif choice == "2":

        print("\n--- Add New Student ---")

        roll = input("Enter Roll Number: ")

        if roll in students:

            print("Student with this Roll Number already exists!")

        else:

            name = input("Enter Student Name: ")

            marks = []

            print("Enter marks for 3 subjects:")

            for i in range(1, 4):

                mark = int(input("Subject " + str(i) + ": "))

                marks.append(mark)

            add_student_record(students, roll, name, marks)

    elif choice == "3":

        roll = input("Enter Roll Number to search: ")

        student = students.get(roll)

        if student is not None:

            print("\n[FOUND] Student Record Found!")

            display_student(roll, student)

        else:

            print("\nStudent not found with Roll Number:", roll)

    elif choice == "4":

        print("\nThank you for using Student Records System.")
        print("Goodbye!")

        break

    else:

        print("\nInvalid Choice! Please enter a number between 1 and 4.")
