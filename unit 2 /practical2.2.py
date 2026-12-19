
# Name: Ankita Mandal
# Roll No: 10218
# Unit: 2
# Question: 2.2
# Program: Functional Data Pipeline & Recursive Toolkit

operation_count = 0


# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive Factorial
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Recursive List Sum
def recursive_sum(arr, n):
    if n == 0:
        return 0
    return arr[n - 1] + recursive_sum(arr, n - 1)


# Recursive Binary Search
def binary_search(arr, low, high, key):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid
    elif arr[mid] > key:
        return binary_search(arr, low, mid - 1, key)
    else:
        return binary_search(arr, mid + 1, high, key)


# Default Argument Function
def greet(name="Student"):
    return "Hello, " + name


# Keyword Argument Function
def student_details(name, course, year):
    return f"Name: {name}, Course: {course}, Year: {year}"


# Local and Global Scope
def perform_operation(a, b, operation="add"):
    global operation_count
    operation_count += 1

    result = 0

    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b

    local_message = "Operation completed"
    print(local_message)

    return result


# Functional Data Pipeline
def data_pipeline(numbers):
    clean_data = list(filter(lambda x: x >= 0, numbers))

    even_numbers = list(filter(lambda x: x % 2 == 0, clean_data))

    discounted_values = list(map(lambda x: x * 0.90, clean_data))

    squared_values = list(map(lambda x: x ** 2, clean_data))

    return clean_data, even_numbers, discounted_values, squared_values


# Main Menu
while True:
    print("\n===== RECURSIVE TOOLKIT & DATA PIPELINE =====")
    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Local and Global Scope")
    print("7. Functional Data Pipeline")
    print("8. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    if choice == 1:
        try:
            n = int(input("Enter number of terms: "))
            if n <= 0:
                print("Enter a positive number.")
                continue
        except ValueError:
            print("Invalid input!")
            continue

        print("Fibonacci Sequence:")
        for i in range(n):
            print(fibonacci(i), end=" ")
        print()

    elif choice == 2:
        try:
            n = int(input("Enter a number: "))
            if n < 0:
                print("Factorial is not defined for negative numbers.")
                continue
        except ValueError:
            print("Invalid input!")
            continue

        print("Factorial =", factorial(n))

    elif choice == 3:
        try:
            arr = list(map(int, input("Enter numbers separated by spaces: ").split()))
        except ValueError:
            print("Invalid list!")
            continue

        print("Recursive List Sum =", recursive_sum(arr, len(arr)))

    elif choice == 4:
        try:
            arr = list(map(int, input("Enter sorted numbers: ").split()))
            key = int(input("Enter number to search: "))
        except ValueError:
            print("Invalid input!")
            continue

        if arr != sorted(arr):
            print("Please enter a sorted list.")
            continue

        result = binary_search(arr, 0, len(arr) - 1, key)

        if result == -1:
            print("Element not found.")
        else:
            print("Element found at index:", result)

    elif choice == 5:
        print(greet())
        print(greet(name="Ankita"))

        print(student_details(
            name="Ankita",
            course="Python",
            year=2
        ))

    elif choice == 6:
        try:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            operation = input("Enter operation (add/subtract/multiply): ").lower()

            if operation not in ["add", "subtract", "multiply"]:
                print("Invalid operation!")
                continue

        except ValueError:
            print("Invalid input!")
            continue

        result = perform_operation(a, b, operation)

        print("Result =", result)
        print("Local variable exists only inside function.")
        print("Global Operation Count =", operation_count)

    elif choice == 7:
        try:
            numbers = list(map(
                float,
                input("Enter numbers separated by spaces: ").split()
            ))
        except ValueError:
            print("Invalid list!")
            continue

        clean, even, discounted, squared = data_pipeline(numbers)

        print("Original List:", numbers)
        print("Cleaned List:", clean)
        print("Even Numbers:", even)
        print("Discounted Values (10%):", discounted)
        print("Squared Values:", squared)

    elif choice == 8:
        print("Exiting program. Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")
        continue
