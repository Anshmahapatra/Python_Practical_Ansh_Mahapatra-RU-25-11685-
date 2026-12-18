# Name: Ansh Mahapatra
# Roll Number: RU-25-11685
# Unit: 2
# Question Number: 2.2

# Functional Data Pipeline & Recursive Toolkit

total_ops = 0   # global counter


def count_op():
    global total_ops
    total_ops += 1


# ---- (a) recursion ----
def fib(n):
    count_op()
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def factorial(n):
    count_op()
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    count_op()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, key, low=0, high=None):
    count_op()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == key:
        return mid
    if lst[mid] < key:
        return binary_search(lst, key, mid + 1, high)
    return binary_search(lst, key, low, mid - 1)


# ---- (b) default / keyword args & scope ----
def greet(name, greeting="Hello", punctuation="!"):
    count_op()
    local_msg = f"{greeting}, {name}{punctuation}"   # local variable
    return local_msg


def scope_demo():
    count_op()
    x = "local x"
    print("Inside function :", x)
    print("Global total_ops:", total_ops)


def get_int(p):
    while True:
        try:
            return int(input(p))
        except ValueError:
            print("Enter a valid integer.")


def get_list(p):
    while True:
        try:
            return [float(v) for v in input(p).replace(",", " ").split()]
        except ValueError:
            print("Enter numbers separated by spaces.")


def menu_recursion():
    n = get_int("Enter n (0-25): ")
    if not 0 <= n <= 25:
        print("n out of range.")
        return
    print("Fibonacci series:", [fib(i) for i in range(n + 1)])
    print("Factorial of", n, "=", factorial(n))
    lst = get_list("Enter numbers for list sum / binary search: ")
    print("Recursive sum:", list_sum(lst))
    lst.sort()
    key = float(input("Search key: "))
    idx = binary_search(lst, key)
    print("Sorted list:", lst)
    print("Found at index", idx if idx != -1 else "-> NOT FOUND")


def menu_args_scope():
    print(greet("Ansh"))
    print(greet("Ansh", "Namaste"))
    print(greet(name="Ansh", punctuation="..."))
    print(greet(punctuation="?", greeting="Hey", name="Ansh"))
    scope_demo()


def menu_pipeline():
    data = get_list("Enter numbers: ")
    non_neg = list(filter(lambda x: x >= 0, data))                   # remove negatives
    evens = list(filter(lambda x: x % 2 == 0, non_neg))             # extract evens
    discounted = list(map(lambda x: round(x * 0.9, 2), non_neg))    # 10% discount
    squared = list(map(lambda x: x ** 2, non_neg))                  # squares
    count_op()
    print("Original            :", data)
    print("After removing neg  :", non_neg)
    print("Even numbers        :", evens)
    print("10% discounted      :", discounted)
    print("Squared             :", squared)


while True:
    print("\n===== RECURSIVE & FUNCTIONAL TOOLKIT =====")
    print("1. Recursion (Fibonacci, Factorial, Sum, Binary Search)")
    print("2. Default/Keyword args & Scope")
    print("3. Lambda-Filter-Map Pipeline")
    print("0. Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        menu_recursion()
    elif ch == "2":
        menu_args_scope()
    elif ch == "3":
        menu_pipeline()
    elif ch == "0":
        print("Total operations executed:", total_ops)
        break
    else:
        print("Invalid choice.")
