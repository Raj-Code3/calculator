def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

while True:

    print("\n--- Basic Calculator ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice>= "5":
        print("Calculator Closed")
        break

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == '1':
            print("Result =", add(num1, num2))

        elif choice == '2':
            print("Result =", subtract(num1, num2))

        elif choice == '3':
            print("Result =", multiply(num1, num2))

        elif choice == '4':
            if num2 == 0:
                print("Cannot divide by zero")
            else:
                print("Result =", divide(num1, num2))

        else:
            print("Invalid Choice")

    except ValueError:
        print("Please enter valid numbers")