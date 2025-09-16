import string

def evaluate_password(password):
    length = len(password) >= 8
    upper = any(char in string.ascii_uppercase for char in password)
    lower = any(char in string.ascii_lowercase for char in password)
    digit = any(char.isdigit() for char in password)
    special = any(char in string.punctuation for char in password)

    if length and upper and lower and digit and special:
        print("✅ Your password is strong!")
    else:
        strength = []
        if not length:
            strength.append("at least 8 characters long")
        if not upper:
            strength.append("at least one uppercase letter")
        if not lower:
            strength.append("at least one lowercase letter")
        if not digit:
            strength.append("at least one digit")
        if not special:
            strength.append("at least one special character")

        print("❌ Weak password. It should have: " + ", ".join(strength))

    
        new_pass = input("Enter a new password: ")
        evaluate_password(new_pass)


password = input("Enter a password: ")
evaluate_password(password)
