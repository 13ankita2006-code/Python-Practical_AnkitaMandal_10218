
# Name: Ankita Mandal
# Roll No: 10218
# Unit: 1
# Question: 1.1
# Program: Menu-Driven Number Theory & Pattern Suite

while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM Calculation")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Enter a numeric choice.")
        continue

    if choice == 1:
        try:
            n = int(input("Enter a positive integer: "))
            if n <= 0:
                print("Please enter a positive number.")
                continue
        except ValueError:
            print("Invalid number!")
            continue

        num = n
        factors = []
        divisor = 2

        while num > 1:
            if num % divisor == 0:
                factors.append(divisor)
                num = num // divisor
            else:
                divisor += 1

        if len(factors) == 1:
            print(n, "is a Prime Number.")
        else:
            print(n, "is not a Prime Number.")

        print("Prime Factors:", factors)

    elif choice == 2:
        try:
            n = int(input("Enter a non-negative integer: "))
            if n < 0:
                print("Please enter a non-negative number.")
                continue
        except ValueError:
            print("Invalid number!")
            continue

        # Armstrong Number Check
        temp = n
        digits = len(str(n))
        total = 0

        while temp > 0:
            digit = temp % 10
            total += digit ** digits
            temp = temp // 10

        if total == n:
            print(n, "is an Armstrong Number.")
        else:
            print(n, "is not an Armstrong Number.")

        # Palindrome Check
        original = n
        reverse = 0

        while n > 0:
            digit = n % 10
            reverse = reverse * 10 + digit
            n = n // 10

        if original == reverse:
            print(original, "is a Palindrome.")
        else:
            print(original, "is not a Palindrome.")

    elif choice == 3:
        try:
            a = int(input("Enter first positive integer: "))
            b = int(input("Enter second positive integer: "))

            if a <= 0 or b <= 0:
                print("Numbers must be positive.")
                continue

        except ValueError:
            print("Invalid input!")
            continue

        x, y = a, b

        # GCD using Euclidean Algorithm
        while b != 0:
            remainder = a % b
            a = b
            b = remainder

        gcd = a
        lcm = (x * y) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:
        try:
            rows = int(input("Enter number of rows: "))

            if rows <= 0:
                print("Rows must be positive.")
                continue

        except ValueError:
            print("Invalid input!")
            continue

        # Numeric Pyramid using Nested Loops
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass  # Placeholder for a future option

    elif choice == 6:
        print("Exiting the program. Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")
        continue
