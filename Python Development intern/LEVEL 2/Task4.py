print("\t\t\t\t Fibonacci Sequence Generator")
print("\t\t\t\t--------------------------------")

def fibonacci_sequence(terms):
    fibonacci_sequence = [0, 1]
    for i in range(2, terms):
        next_term = fibonacci_sequence[i-1] + fibonacci_sequence[i-2]
        fibonacci_sequence.append(next_term)
    return fibonacci_sequence[:terms]  

while True:
    terms = int(input("Enter the number of terms in the Fibonacci sequence: "))
    if terms <= 0:
        print("⚠ Please enter a positive integer")
        continue
    else:
        fib_sequence = fibonacci_sequence(terms)
        print(f"Fibonacci sequence up to {terms} terms: {fib_sequence}")

    again = input("Do you want to calculate again? (yes/no): ").lower()
    if again == 'yes':
        continue
    else:
        print("👋 Thank you for using the Fibonacci Sequence Generator!")
        break
