
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number!")


# Unit Converter
def unit_converter():

    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Kilometer to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilogram to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose conversion (1-4): ")

        if choice == "4":
            break

        if choice not in ["1", "2", "3"]:
            print("Invalid choice!")
            continue

        value = read_number("Enter value: ")

        if choice == "1":
            result = value * 0.621371
            print("Miles:", result)

        elif choice == "2":
            result = (value * 9 / 5) + 32
            print("Fahrenheit:", result)

        elif choice == "3":
            result = value * 2.20462
            print("Pounds:", result)


# Main Calculator
def main():

    while True:

        print("\n===== PYTHON CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Converter")
        print("6. Quit")

        choice = input("Choose an option (1-6): ")

        if choice == "6":
            print("Thank you for using calculator!")
            break

        elif choice == "5":
            unit_converter()
            continue

        elif choice not in ["1", "2", "3", "4"]:
            print("Invalid choice!")
            continue

        a = read_number("Enter first number: ")
        b = read_number("Enter second number: ")

        if choice == "1":
            print("Result:", a + b)

        elif choice == "2":
            print("Result:", a - b)

        elif choice == "3":
            print("Result:", a * b)

        elif choice == "4":
            if b == 0:
                print("Cannot divide by zero!")
            else:
                print("Result:", a / b)


if __name__ == "__main__":
    main()
