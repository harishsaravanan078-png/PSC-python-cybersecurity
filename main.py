print("...... PASSWORD STRENGTH CHECKER......")

password = input("Enter your password: ")

# Conditions
length_ok = len(password) >= 8
has_upper = any(char.isupper() for char in password)
has_lower = any(char.islower() for char in password)
has_digit = any(char.isdigit() for char in password)
has_special = any(char in "@#$_&-+*:;!?" for char in password)

# Score calculation (sum() needs iterable → use a list)
score = sum([length_ok, has_upper, has_lower, has_digit, has_special])

# Strength check (elif condition was wrong)
if score == 5:
    strength = "💪 Very Strong Password"
elif score >= 3:
    strength = "🤗 Moderate Password"
else:
    strength = "😵 Weak Password"

# Output
print("\nPassword Strength:", strength)

print("\nDetails:")
print("✓ Length >= 8 characters" if length_ok else "✗ Too short (min 8 characters)")
print("✓ Contains uppercase letter" if has_upper else "✗ No uppercase letter")
print("✓ Contains lowercase letter" if has_lower else "✗ No lowercase letter")
print("✓ Contains digit" if has_digit else "✗ No digit")
print("✓ Contains special character" if has_special else "✗ No special character")
