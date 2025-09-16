def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y != 0:
        return x / y
    else:
        return "Error! Division by zero is not possible"

def modulus(x, y):
    return x % y

print("\t\tBasic Calculator")
print("\t\t----------------")

while True:
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        operator = input("Enter an operator (+, -, *, /, %): ").strip()

        if operator == "+":
            result = add(num1, num2)
        elif operator == "-":
            result = subtract(num1, num2)
        elif operator == "*":
            result = multiply(num1, num2)
        elif operator == "/":
            result = divide(num1, num2)
        elif operator == "%":
            result = modulus(num1, num2)
        else:
            print("Error: Invalid operator")
            continue

        print(f"The result of {num1} {operator} {num2} is: {result}")

    except ValueError:
        print("Error: Please enter valid numbers.")
        continue

    continue_choice = input("Want to perform another calculation? (yes to continue, no to exit): ").strip().lower()
    if continue_choice != "yes":
        print("Thank you... Exiting!!!")
        break
