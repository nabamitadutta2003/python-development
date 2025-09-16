def is_palindrome(s):
    return s == s[::-1]

print("\t\tPalindrome Checker")
print("\t\t------------------")

while True:
    user_input = input("Enter a string: ").strip()
    
    if is_palindrome(user_input):
        print(f"'{user_input}' is a palindrome ✅")
    else:
        print(f"'{user_input}' is NOT a palindrome ❌")
    
    continue_choice = input("Want to check another string? (yes to continue, no to exit): ").strip().lower()
    if continue_choice != "yes":
        print("Thank you... Exiting!!! 👋")
        break
