
import csv


def read_all_students(filename):

    with open(filename, "r") as file:

        reader = csv.DictReader(file)

        print("\n========== ALL ENROLLED STUDENTS ==========")

        count = 0

        for student in reader:

            print("Roll No:", student["RollNo"],
                  "| Name:", student["Name"],
                  "| Subject:", student["Subject"],
                  "| Marks:", student["Marks"])

            count += 1

        print("\nTotal Records:", count)


def filter_students_above_threshold(filename, threshold=50):

    with open(filename, "r") as file:

        reader = csv.DictReader(file)

        print("\n========== STUDENTS WITH MARKS > 50 ==========")

        count = 0

        for student in reader:

            marks = int(student["Marks"])

            if marks > threshold:

                print("Roll No:", student["RollNo"],
                      "| Name:", student["Name"],
                      "| Subject:", student["Subject"],
                      "| Marks:", marks)

                count += 1

        print("\nQualified Students Count:", count)


filename = "students_data.csv"

with open(filename, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["RollNo", "Name", "Subject", "Marks"])

    writer.writerow([101, "Aman", "Python", 85])
    writer.writerow([102, "Riya", "Python", 92])
    writer.writerow([103, "Karan", "Python", 45])
    writer.writerow([104, "Neha", "Python", 78])
    writer.writerow([105, "Rohit", "Python", 38])
    writer.writerow([106, "Pooja", "Python", 62])


while True:

    print("\n===================================")
    print("       STUDENT RESULT ANALYSIS SYSTEM")
    print("===================================")

    print("\nSelect an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":

        read_all_students(filename)

    elif choice == "2":

        filter_students_above_threshold(filename, 50)

    elif choice == "3":

        print("\nThank you for using Student Result Analysis System. Goodbye!")

        break

    else:

        print("\nInvalid Choice! Please enter a number between 1 and 3.")
