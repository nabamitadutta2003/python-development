def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

print("              Temperature Converter")
print("              ---------------------")

while True:
    print("\nEnter 'c' for Celsius or 'f' for Fahrenheit")
    
    try:
        temp = float(input("Enter the temperature value: "))
        unit = input("Enter the unit of measurement (c/f): ").strip().lower()

        if unit == 'c':
            converted_temp = celsius_to_fahrenheit(temp)
            print(f"{temp}°C is equal to {converted_temp:.2f}°F")
        elif unit == 'f':
            converted_temp = fahrenheit_to_celsius(temp)
            print(f"{temp}°F is equal to {converted_temp:.2f}°C")
        else:
            print("Invalid unit of measurement. Please enter 'c' for Celsius or 'f' for Fahrenheit.")
            continue

    except ValueError:
        print("Invalid input! Please enter a number for temperature.")
        continue

    continue_choice = input("Want to perform another temperature conversion? (yes to continue, no to exit): ").strip().lower()
    if continue_choice != 'yes':
        print("Exiting... Goodbye!")
        break
