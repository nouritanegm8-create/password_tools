import random
import string
# generate password
def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""
    for i in range(length):
        password += random.choice(characters)
    return password
# check password strength
def check_password(password):
    length = len(password)
    has_digit = any(char.isdigit() for char in password)
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_symbol = any(char in string.punctuation for char in password)
    score = 0
    
    if length >= 8:
        score += 1
    if has_digit:
        score += 1
    if has_upper and has_lower:
        score += 1
    if has_symbol:
        score += 1
    if score <= 1:
        return "weak❌"
    elif score == 2:
        return "medium"
    else:
        return "strong🔐"

    

