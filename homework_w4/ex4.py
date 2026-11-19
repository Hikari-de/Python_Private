# Exercise 4: Extension


def calculate(a, b, operation):
    """Do a math operation on a and b.

    Supported operations: add, subtract, multiply, divide.
    Return None if we divide by zero or the operation is unknown.
    """
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            return None
        return a / b
    else:
        return None


print(calculate(6, 3, "add"))  # 9
print(calculate(6, 3, "subtract"))  # 3
print(calculate(6, 3, "multiply"))  # 18
print(calculate(6, 3, "divide"))  # 2.0
print(calculate(6, 0, "divide"))  # None (divide by zero)
print(calculate(6, 3, "power"))  # None (unknown operation)
