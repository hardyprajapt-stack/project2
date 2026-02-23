# Pattern Generator and Number Analyzer (Without try-except)

def pattern_generator():
    rows = int(input("Enter the number of rows for the triangle: "))

    if rows <= 0:
        print("Row count must be positive!")
        return

    for i in range(1, rows + 1):
        print("*" * i)


def number_analyzer():
    start = int(input("Enter the start of the range: "))
    end = int(input("Enter the end of the range: "))

    if end <= start:
        print("End number must be greater than start number!")
        return

    total = 0
    for num in range(start, end + 1):
        if num % 2 == 0:
            print(num, "is Even")
        else:
            print(num, "is Odd")
        total += num

    print("Sum of all numbers:", total)


def main():
    print("Welcome to the Pattern Generator and Number Analyzer!")

    while True:
        print("\nMenu:")
        print("1. Generate Pattern")
        print("2. Analyze Numbers")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            pattern_generator()
        elif choice == "2":
            number_analyzer()
        elif choice == "3":
            print("Thank you for using the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


# Program start
main()



# Pattern Generator and Number Analyzer part 2

def pattern_generator():
    try:
        rows = int(input("Enter the number of rows for the triangle: "))
        if rows <= 0:
            print("Row count must be positive!")
            return
        for i in range(1, rows + 1):
            print("*" * i)
    except ValueError:
        print("Please enter a valid number!")

def number_analyzer():
    try:
        start = int(input("Enter the start of the range: "))
        end = int(input("Enter the end of the range: "))
        if end <= start:
            print("End number must be greater than start number!")
            return

        total = 0
        for num in range(start, end + 1):
            if num % 2 == 0:
                print(f"{num} is Even")
            else:
                print(f"{num} is Odd")
            total += num
        print(f"Sum of all numbers: {total}")
    except ValueError:
        print("Please enter a valid number!")

def main():
    print("Welcome to the Pattern Generator and Number Analyzer!")

    while True:
        print("\nMenu:")
        print("1. Generate Pattern")
        print("2. Analyze Numbers")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            pattern_generator()
        elif choice == '2':
            number_analyzer()
        elif choice == '3':
            print("Thank you for using the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# Program start
main()