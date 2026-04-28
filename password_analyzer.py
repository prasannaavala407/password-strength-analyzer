def check_password_strength(password):
    score = 0
    feedback = []
    
    # 1. Length check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password 8 characters kanna ekkuva undali")
    
    # 2. Capital letter check
    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Oka Capital letter pettu - A, B, C laanti")
    
    # 3. Small letter check
    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Oka small letter pettu - a, b, c laanti")
    
    # 4. Number check
    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Oka number pettu - 1, 2, 3 laanti")
    
    # 5. Special character check
    special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    if any(c in special_chars for c in password):
        score += 1
    else:
        feedback.append("Oka special character pettu - @, #, $ laanti")
    
    # Final Result
    if score == 5:
        strength = "STRONG 💪"
    elif score >= 3:
        strength = "MEDIUM ⚠️"
    else:
        strength = "WEAK ❌"
    
    return strength, feedback

# Main program
print("=== Password Strength Analyzer ===")
user_password = input("Nee password type chey: ")
result, suggestions = check_password_strength(user_password)

print(f"\nPassword Strength: {result}")
if suggestions:
    print("\nImprove cheyyadaniki tips:")
    for tip in suggestions:
        print(f"- {tip}")
else:
    print("Super! Nee password chala strong ga undi 🎉")
