def add(a, b):
    return a + b    

def subtract(a, b):
    return a - b        

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

print("Select operation:")

a=float(input("Enter first number: "))
b=float(input("Enter second number: "))

print("addition: ", add(a, b))
print("subtraction: ", subtract(a, b))
print("multiplication: ", multiply(a, b))
print("division: ", divide(a, b))