# Name: Ansh Mahapatra
# Roll Number: RU-25-11685
# Unit: 2
# Question Number: 2.3

# Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []
attempts = 0


def calculate(op, a, b=None):
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    if op == "mul":
        return a * b
    if op == "div":
        return a / b                       # may raise ZeroDivisionError
    if op == "pow":
        return math.pow(a, b)              # may raise OverflowError / ValueError
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number.")
        return math.sqrt(a)
    if op == "log":
        return math.log(a)                 # ValueError if a <= 0
    if op == "sin":
        return math.sin(math.radians(a))
    if op == "cos":
        return math.cos(math.radians(a))
    if op == "tan":
        return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")


TWO_ARG = ["add", "sub", "mul", "div", "pow"]
ONE_ARG = ["sqrt", "log", "sin", "cos", "tan"]

print("Operations:", ", ".join(TWO_ARG + ONE_ARG), "| type 'history' or 'exit'")
while True:
    op = input("\nOperation: ").strip().lower()
    if op == "exit":
        break
    if op == "history":
        for i, h in enumerate(history, 1):
            print(i, h)
        continue
    attempts += 1
    try:
        a = float(input("Enter number: "))
        b = float(input("Enter second number: ")) if op in TWO_ARG else None
        result = calculate(op, a, b)
    except NegativeSqrtError as e:
        print("Custom error:", e)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError:
        print("Error: Result is too large (overflow).")
    except ValueError as e:
        print("Value error:", e)
    else:
        print("Result =", round(result, 6))
        history.append({"op": op, "a": a, "b": b, "result": round(result, 6)})
    finally:
        print(f"[AUDIT] attempts={attempts}, successful={len(history)}, failed={attempts - len(history)}")

print("\nFinal history:")
for h in history:
    print(h)
