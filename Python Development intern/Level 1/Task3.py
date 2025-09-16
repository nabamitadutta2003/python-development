import re

def is_valid_email(email):
    email_regex = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
    return bool(email_regex.match(email))

print("             Email Validator")
print("             ----------------")

while True:
    email = input("Enter an email address to validate: ").strip()
    
    if is_valid_email(email):
        print(f"'{email}' is a valid email address ✅")
    else:
        print(f"'{email}' is NOT a valid email address ❌")
    
    continue_choice = input("Want to validate another email address? (yes to continue, no to exit): ").strip().lower()
    if continue_choice != "yes":
        print("Exiting... Goodbye! 👋")
        break
