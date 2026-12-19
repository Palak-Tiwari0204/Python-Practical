# Name     : <Your Name>
# Roll No  : <Your Roll No>
# Unit     : 1
# Question : 1.1

"""1.1 Menu-Driven Number Theory & Pattern Suite"""


def read_int(prompt, minimum=0):
    """Keep asking until the user types a whole number >= minimum."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)               # explicit type casting: str -> int
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if value < minimum:
            print(f"Please enter a number >= {minimum}.")
            continue
        return value


while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime factors & prime check")
    print("2. Armstrong & palindrome check")
    print("3. GCD and LCM")
    print("4. Numeric pyramid")
    print("5. Perfect number check (coming soon)")
    print("0. Exit")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        num = read_int("Enter a number (>= 2): ", 2)
        factors = []
        n = num
        divisor = 2
        while divisor * divisor <= n:
            while n % divisor == 0:
                factors.append(divisor)
                n //= divisor
            divisor += 1
        if n > 1:
            factors.append(n)
        print("Prime factors:", " x ".join(str(f) for f in factors))
        if len(factors) == 1:
            print(num, "is a PRIME number.")
        else:
            print(num, "is NOT a prime number.")

    elif choice == "2":
        num = read_int("Enter a non-negative number: ")
        digits = str(num)                   # type casting: int -> str
        power = len(digits)
        total = 0
        for d in digits:
            total += int(d) ** power
        if total == num:
            print(num, "is an Armstrong number.")
        else:
            print(num, "is NOT an Armstrong number.")
        if digits == digits[::-1]:
            print(num, "is a palindrome.")
        else:
            print(num, "is NOT a palindrome.")

    elif choice == "3":
        a = read_int("Enter first positive number: ", 1)
        b = read_int("Enter second positive number: ", 1)
        x, y = a, b
        while y != 0:                       # Euclidean algorithm
            x, y = y, x % y
        gcd = x
        lcm = a * b // gcd
        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == "4":
        rows = read_int("Enter number of rows (1-9): ", 1)
        if rows > 9:
            print("Maximum is 9 rows.")
            continue
        for i in range(1, rows + 1):
            for space in range(rows - i):
                print(" ", end="")
            for j in range(1, i + 1):       # ascending part
                print(j, end="")
            for j in range(i - 1, 0, -1):   # descending part
                print(j, end="")
            print()

    elif choice == "5":
        pass                                # placeholder for a future option
        print("This option is not available yet.")

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
        continue
