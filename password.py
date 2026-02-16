import re

def check_password_strength(password):
    # Define regex patterns
    uppercase = r"[A-Z]"
    lowercase = r"[a-z]"
    digit = r"[0-9]"
    symbol = r"[!@#$%^&*(),.?\":{}|<>]"

    missing = []

    # Check each condition
    if not re.search(uppercase, password):
        missing.append("uppercase letter")
    if not re.search(lowercase, password):
        missing.append("lowercase letter")
    if not re.search(digit, password):
        missing.append("number")
    if not re.search(symbol, password):
        missing.append("symbol")

    # Determine strength
    length = len(password)
    if length < 6 or len(missing) >= 3:
        strength = "Weak"
    elif length >= 6 and len(missing) == 2:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, missing

# --- Main Program --- #
password = input("Enter your password: ")
strength, missing = check_password_strength(password)

print(f"\nPassword Strength: {strength}")

if missing:
    print("Missing conditions:")
    for condition in missing:
        print(f"- {condition}")
else:
    print("All conditions met! ✅")
