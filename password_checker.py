import re

def check_strength(password):
    strength = 0

    if len(password) >= 8:
        strength += 1
    if re.search("[a-z]", password):
        strength += 1
    if re.search("[A-Z]", password):
        strength += 1
    if re.search("[0-9]", password):
        strength += 1
    if re.search("[@#$%^&+=]", password):
        strength += 1

    if strength <= 2:
        return "Weak ❌"
    elif strength == 3 or strength == 4:
        return "Moderate ⚠️"
    else:
        return "Strong ✅"

def main():
    password = input("Enter password: ")
    result = check_strength(password)
    print(f"Password strength: {result}")

if __name__ == "__main__":
    main()