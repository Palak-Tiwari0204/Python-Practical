# Name     : <Your Name>
# Roll No  : <Your Roll No>
# Unit     : 2
# Question : 2.2
"""Functional Data Pipeline & Recursive Toolkit."""

operations_count = 0        # global variable tracking total operations executed


# ---------- (a) Recursive functions ----------
def fibonacci(n):
    """Return the first n Fibonacci numbers using recursion."""
    if n <= 0:
        return []
    if n == 1:
        return [0]
    if n == 2:
        return [0, 1]
    seq = fibonacci(n - 1)
    return seq + [seq[-1] + seq[-2]]


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(items):
    if not items:
        return 0
    return items[0] + recursive_sum(items[1:])


def binary_search(items, target, low=0, high=None):
    """Recursive binary search on a sorted list. Returns index or -1."""
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return binary_search(items, target, mid + 1, high)
    return binary_search(items, target, low, mid - 1)


# ---------- (b) Arguments and scope ----------
def track_operation(name):
    """Uses the global keyword to update the global counter."""
    global operations_count
    operations_count += 1
    local_message = f"Operation #{operations_count}: {name}"   # local variable
    return local_message


def greet(name, greeting="Hello", punctuation="!"):
    """Default arguments demo."""
    return f"{greeting}, {name}{punctuation}"


def rectangle_area(length, width, unit="cm"):
    """Keyword arguments demo."""
    return f"{length * width} sq {unit}"


def read_number_list(prompt):
    while True:
        text = input(prompt).split()
        try:
            return [float(t) for t in text] if text else []
        except ValueError:
            print("Please enter only numbers separated by spaces.")


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def show(value):
    return f"{value:g}"


while True:
    print("\n===== FUNCTIONAL TOOLKIT =====")
    print("1. Recursive functions")
    print("2. Arguments & scope demo")
    print("3. Data transformation pipeline")
    print("0. Exit")
    choice = input("Enter choice: ").strip()

    if choice == "1":
        print(track_operation("recursion menu"))
        n = read_int("Terms for Fibonacci: ")
        print("Fibonacci :", fibonacci(n))
        n = read_int("Number for factorial (>= 0): ")
        if n < 0 or n > 500:
            print("Choose a number between 0 and 500.")
        else:
            print(f"{n}! =", factorial(n))
        nums = read_number_list("Numbers for recursive sum/search: ")
        print("Recursive sum :", show(recursive_sum(nums)))
        sorted_nums = sorted(nums)
        print("Sorted list   :", [show(x) for x in sorted_nums])
        target = read_number_list("Value to search (one number): ")
        if target:
            idx = binary_search(sorted_nums, target[0])
            print("Found at index" if idx != -1 else "Not found", idx if idx != -1 else "")

    elif choice == "2":
        print(track_operation("arguments demo"))
        print(greet("Asha"))                                   # defaults
        print(greet("Ravi", "Welcome"))                        # positional override
        print(greet(punctuation="?", name="Meena"))            # keyword arguments
        print("Area:", rectangle_area(width=4, length=5))      # keyword, any order
        print("Area:", rectangle_area(3, 2, unit="m"))
        print(track_operation("scope demo"))
        print("Global operations_count =", operations_count)

    elif choice == "3":
        print(track_operation("pipeline"))
        data = read_number_list("Enter numbers (some negative): ")
        if not data:
            print("No data entered.")
            continue
        try:
            disc = float(input("Discount percent (e.g. 10): "))
        except ValueError:
            print("Invalid discount, using 10%.")
            disc = 10.0
        non_negative = list(filter(lambda x: x >= 0, data))
        evens = list(filter(lambda x: x % 2 == 0, non_negative))
        discounted = list(map(lambda x: x * (1 - disc / 100), non_negative))
        squared = list(map(lambda x: x ** 2, non_negative))
        print("Cleaned (no negatives):", [show(x) for x in non_negative])
        print("Even numbers          :", [show(x) for x in evens])
        print(f"After {disc:g}% discount  :", [show(round(x, 2)) for x in discounted])
        print("Squared values        :", [show(x) for x in squared])

    elif choice == "0":
        print(f"Total operations executed: {operations_count}. Goodbye!")
        break

    else:
        print("Invalid choice.")
        continue
