# Name: Ansh Mahapatra
# Roll Number: RU-25-11685
# Unit: 1
# Question Number: 1.1

# Menu-Driven Number Theory & Pattern Suite

def get_int(prompt):
    """Read an integer with type casting and validation."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a whole number.")


def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def prime_option():
    n = get_int("Enter a number (>= 2): ")
    if n < 2:
        print("Number must be >= 2.")
        return
    f = prime_factors(n)
    print("Prime factors of", n, ":", f)
    print(n, "is a PRIME number." if len(f) == 1 else "is NOT a prime number.")


def armstrong_palindrome_option():
    n = get_int("Enter a non-negative number: ")
    if n < 0:
        print("Number must be non-negative.")
        return
    s = str(n)                      # type casting int -> str
    power = len(s)
    total = 0
    for ch in s:
        total += int(ch) ** power   # type casting str -> int
    print(n, "is an Armstrong number." if total == n else "is NOT an Armstrong number.")
    print(n, "is a Palindrome." if s == s[::-1] else "is NOT a Palindrome.")


def gcd_lcm_option():
    a = get_int("Enter first number: ")
    b = get_int("Enter second number: ")
    x, y = abs(a), abs(b)
    while y != 0:
        x, y = y, x % y
    gcd = x
    if gcd == 0:
        print("GCD/LCM undefined for 0 and 0.")
        return
    lcm = abs(a * b) // gcd
    print("GCD =", gcd)
    print("LCM =", lcm)


def pyramid_option():
    rows = get_int("Enter number of rows: ")
    if rows <= 0:
        print("Rows must be positive.")
        return
    for i in range(1, rows + 1):
        for _ in range(rows - i):
            print(" ", end=" ")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime factors & prime check")
    print("2. Armstrong & Palindrome check")
    print("3. GCD / LCM")
    print("4. Numeric pyramid pattern")
    print("5. (Future option)")
    print("0. Exit")
    choice = input("Enter your choice: ").strip()

    if choice not in ["0", "1", "2", "3", "4", "5"]:
        print("Invalid choice! Try again.")
        continue                    # re-prompt on invalid choice

    if choice == "0":
        print("Goodbye!")
        break                       # exit the loop
    elif choice == "1":
        prime_option()
    elif choice == "2":
        armstrong_palindrome_option()
    elif choice == "3":
        gcd_lcm_option()
    elif choice == "4":
        pyramid_option()
    elif choice == "5":
        pass                        # placeholder for a future option
