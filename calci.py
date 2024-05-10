import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Division by zero"

def power(a, b):
    return a ** b

def square_root(a):
    if a >= 0:
        return math.sqrt(a)
    else:
        return "Error: Negative number"

def calculator():
    print("=== Big Python Calculator ===")
    while True:
        print("\nSelect operation:")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        print("5. Power (^)")
        print("6. Square Root (√)")
        print("7. Exit")

        choice = input("Enter choice (1-7): ")

        if choice == "7":
            print("Exiting calculator. Goodbye!")
            break

        if choice in ["1", "2", "3", "4", "5"]:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == "1":
                print(f"Result: {add(num1, num2)}")
            elif choice == "2":
                print(f"Result: {subtract(num1, num2)}")
            elif choice == "3":
                print(f"Result: {multiply(num1, num2)}")
            elif choice == "4":
                print(f"Result: {divide(num1, num2)}")
            elif choice == "5":
                print(f"Result: {power(num1, num2)}")

        elif choice == "6":
            num = float(input("Enter number: "))
            print(f"Result: {square_root(num)}")
        else:
            print("Invalid input! Please choose 1-7.")

calculator()
def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return 'Error: Division by zero'
def power(a, b):
    return a ** b
import math
def square_root(a):
    if a >= 0:
        return math.sqrt(a)
    else:
        return 'Error: Negative number'
def modulo(a, b):
    return a % b
def factorial(n):
    if n < 0:
        return 'Error: Negative number'
    result = 1
    for i in range(1, n+1):
        result *= i
    return result
def logarithm(a, base=10):
    if a > 0:
        return math.log(a, base)
    else:
        return 'Error: Non-positive number'
def calculator_demo():
    print('Basic operations demo:')
    print('Add: ', add(2,3))
    print('Subtract: ', subtract(5,2))
    print('Multiply: ', multiply(3,4))
    print('Divide: ', divide(10,2))
    print('Power: ', power(2,3))
    print('Square root: ', square_root(16))
    print('Modulo: ', modulo(10,3))
    print('Factorial: ', factorial(5))
    print('Logarithm: ', logarithm(100))

if __name__ == '__main__':
    calculator_demo()
