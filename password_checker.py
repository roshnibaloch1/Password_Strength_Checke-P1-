import hmac  # Timing attacks se bachne ke liye 

def password_strength_checker():
    print("--- DecodeLabs: Password Scanner (Project 1) ---")
    
    # User input (Raw Byte Stream) 
    password = input("Enter password: ")

    # 1. Zero Point: Length Policy 
    if len(password) < 8:
        print("FAIL: Minimum 8 characters required (Brute-force risk).") 
        return

    # 2. Entropy Analysis: Pattern Recognition 
    # O(n) Efficiency: Linear scan using C-optimized functions 
    has_upper  = any(c.isupper() for c in password) 
    has_digit  = any(c.isdigit() for c in password) 
    
    # Unicode search space check 
    symbols = "!@#$%^&*()-_=+[{]};:'\",<.>/?|\\" 
    has_symbol = any(c in symbols for c in password) 

    # 3. IPO Model: Scoring & Classification 
    score = sum([len(password) >= 8, has_upper, has_digit, has_symbol])

    print("-" * 35)
    if score == 4:
        strength, msg = "STRONG", "Gatekeeper Pass: Policy met." 
    elif score == 3:
        strength, msg = "MEDIUM", "Increase entropy for safety."
    else:
        strength, msg = "WEAK", "High vulnerability: Follow Zero Point." 

    print(f"STRENGTH: {strength}\nSCORE: {score}/4\nNOTE: {msg}")
    print("-" * 35)

    # 4. Advanced: Constant time comparison 
    # is_valid = hmac.compare_digest(password, "MasterKey123!") 

if __name__ == "__main__":
    password_strength_checker()