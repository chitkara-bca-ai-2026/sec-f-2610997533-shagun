
def store_student(filename, name, marks):

    with open(filename, "a") as file:

        file.write(name + "," + str(marks) + "\n")

    print("[SUCCESS] Record for", name, "stored successfully.")


def display_and_calculate_average(filename):

    with open(filename, "r") as file:

        records = file.readlines()

    print("\n========== STUDENT MARKS LEDGER ==========")
    print("No.   Student Name      Marks Obtained")
    print("------------------------------------------")

    total_marks = 0
    marks_list = []

    for i, record in enumerate(records, start=1):

        data = record.strip().split(",")

        name = data[0]
        marks = int(data[1])

        marks_list.append(marks)
        total_marks += marks

        print(i, "    ", name, "             ", marks)

    if len(marks_list) > 0:

        average = total_marks / len(marks_list)

        print("------------------------------------------")
        print("Total Students:", len(marks_list))
        print("Total Marks:", total_marks)
        print("Class Average:", format(average, ".2f"))

    else:

        print("No student records found.")


filename = "student_marks.txt"

with open(filename, "a") as file:

    if file.tell() == 0:

        file.write("Aman,85\n")
        file.write("Riya,92\n")
        file.write("Karan,78\n")


while True:

    print("\n===================================")
    print("     STUDENT MARKS FILE TOOL")
    print("===================================")

    print("\nSelect an operation:")
    print("1. Display Records and Class Average")
    print("2. Add a Student Marks")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":

        display_and_calculate_average(filename)

    elif choice == "2":

        name = input("Enter Student Name: ")

        try:

            marks = int(input("Enter Marks (0-100): "))

            if marks >= 0 and marks <= 100:

                store_student(filename, name, marks)

            else:

                print("Invalid Marks! Enter marks between 0 and 100.")

        except ValueError:

            print("Invalid Input! Please enter integer marks.")

    elif choice == "3":

        print("\nThank you for using Student Marks Tool. Goodbye!")

        break

    else:

        print("\nInvalid Choice! Please enter a number between 1 and 3.")
