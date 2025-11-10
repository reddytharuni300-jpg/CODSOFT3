import random
import string

def generate_password(length):
    """Generates a strong, random password of the specified length."""
    
    # Define character sets
    lowercase_letters = string.ascii_lowercase
    uppercase_letters = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation
    
    # Combine all character types into one pool
    all_chars = lowercase_letters + uppercase_letters + digits + symbols
    
    # Ensure the password length is reasonable
    if length < 4:
        # A length of at least 4 ensures at least one of each type below
        print("Warning: Recommended minimum length is 4 for strong passwords.")
        
    # Ensure the password contains at least one of each type for strength
    password_chars = []
    
    # Add at least one of each type
    if length >= 1:
        password_chars.append(random.choice(lowercase_letters))
    if length >= 2:
        password_chars.append(random.choice(uppercase_letters))
    if length >= 3:
        password_chars.append(random.choice(digits))
    if length >= 4:
        password_chars.append(random.choice(symbols))
        
    # Fill the rest of the password length with random choices from the full pool
    if length > len(password_chars):
        # Generate remaining characters
        remaining_length = length - len(password_chars)
        password_chars.extend(random.choices(all_chars, k=remaining_length))
    
    # Shuffle the list to randomize the position of the forced characters
    random.shuffle(password_chars)
    
    # Join the list of characters to form the final password string
    generated_password = "".join(password_chars)
    
    return generated_password

def main():
    print("\n--- Random Password Generator ---")
    
    while True:
        try:
            length = int(input("Enter the desired length of the password: "))
            
            if length <= 0:
                print("Password length must be a positive number.")
                continue
                
            password = generate_password(length)
            
            print("\nGenerated Password:")
            [span_0](start_span)print(f"{password}") # Display the Password[span_0](end_span)
            break # Exit the loop after successful generation
            
        except ValueError:
            print("Invalid input. Please enter a valid number for the length.")

if _name_ == "_main_":
    main()