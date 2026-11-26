
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None
    return a / b


def modulus(a, b):
    if b == 0:
        return None
    return a % b


def power(base, exp=2):
    return base ** exp


def format_number(num):
    if num == int(num):
        return int(num)
    return num


history = []

while True:

    print("\n===================================")
    print("   ENTERPRISE MODULAR UTILITY CALCULATOR")
    print("===================================")

    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus / Remainder (%)")
    print("6. Power / Exponentiation")
    print("7. View Calculation History")
    print("8. Exit")

    choice = input("\nEnter your choice (1-8): ")

    if choice == "1":

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = add(a, b)
        result = format_number(result)

        record = str(format_number(a)) + " + " + str(format_number(b)) + " = " + str(result)

        history.append(record)

        print("[RESULT]", record)

    elif choice == "2":

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = subtract(a, b)
        result = format_number(result)

        record = str(format_number(a)) + " - " + str(format_number(b)) + " = " + str(result)

        history.append(record)

        print("[RESULT]", record)

    elif choice == "3":

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = multiply(a, b)
        result = format_number(result)

        record = str(format_number(a)) + " * " + str(format_number(b)) + " = " + str(result)

        history.append(record)

        print("[RESULT]", record)

    elif choice == "4":

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = divide(a, b)

        if result is None:

            print("Error! Division by zero is not allowed.")

        else:

            result = format_number(result)

            record = str(format_number(a)) + " / " + str(format_number(b)) + " = " + str(result)

            history.append(record)

            print("[RESULT]", record)

    elif choice == "5":

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = modulus(a, b)

        if result is None:

            print("Error! Modulus by zero is not allowed.")

        else:

            result = format_number(result)

            record = str(format_number(a)) + " % " + str(format_number(b)) + " = " + str(result)

            history.append(record)

            print("[RESULT]", record)

    elif choice == "6":

        base = float(input("Enter base number: "))

        exp = input("Enter exponent (Press Enter for default square): ")

        if exp == "":

            result = power(base)

            record = str(format_number(base)) + " ** 2 = " + str(format_number(result))

        else:

            exp = float(exp)

            result = power(base, exp)

            record = str(format_number(base)) + " ** " + str(format_number(exp)) + " = " + str(format_number(result))

        history.append(record)

        print("[RESULT]", record)

    elif choice == "7":

        print("\n========== CALCULATION HISTORY ==========")

        if len(history) == 0:

            print("No calculations performed yet.")

        else:

            for item in history:
                print(item)

        print("=========================================")

    elif choice == "8":

        print("\nThank you for using Utility Calculator!")
        print("Goodbye!")

        break

    else:

        print("\nInvalid Choice! Please enter a number between 1 and 8.")
