password = input("Enter your password: ")

length_ok = len(password) >= 8
has_digit = False
has_upper = False
has_lower = False

for char in password:
    if char.isdigit():
        has_digit = True
    if char.isupper():
        has_upper = True
    if char.islower():
        has_lower = True

print("\n--- Password Report ---")
print(f"Length 8+ : {length_ok}")
print(f"Has Number: {has_digit}")
print(f"Has Capital Letter: {has_upper}")
print(f"Has Small Letter: {has_lower}")

if length_ok and has_digit and has_upper and has_lower:
    print("\nResult: STRONG Password ✅")
else:
    print("\nResult: WEAK Password ❌")
    print("Tip: Use 8+ characters with numbers, capital & small letters")
