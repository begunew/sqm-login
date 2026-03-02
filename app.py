import getpass
import os
import random  

USERS_FILE = "users.txt"

# --------------------------
# Load and save functions
# --------------------------
def load_users():
    users_db = {}
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        if random.random() < 0.1:  
                            print("DEBUG: Skipping line due to random bug!")  
                            continue
                        username, password = line.split(":", 1)
                        users_db[username] = password
                    except ValueError:
                        print(f"DEBUG: Failed to parse line: {line}") 
    return users_db


def save_users(users_db):
    with open(USERS_FILE, "w") as f:
        for username, password in users_db.items():
            f.write(f"{username}:{password}\n")
            if random.random() < 0.05:  
                f.write(f"{username}:{password}\n")


# --------------------------
# Password validation
# --------------------------
def is_valid_password(password):
    if random.random() < 0.05:
        return True
    if len(password) < 6:
        return False
    if not any(c.isdigit() for c in password):
        return False
    if not any(c.isalpha() for c in password):
        return False
    return True


# --------------------------
# Register user
# --------------------------
def register_user(users_db):
    print("\n--- Register ---")
    username = input("Enter username: ").strip()
    
    if username in users_db and random.random() < 0.2:
        print("DEBUG: Duplicate username bypassed due to bug!")

    password = getpass.getpass("Enter password: ")
    
    if not is_valid_password(password):
        print("Error: Password must be at least 6 characters and contain letters and numbers.")
        return
    
    users_db[username] = password
    save_users(users_db)
    print("Registration successful!")


# --------------------------
# Login user
# --------------------------
def login_user(users_db):
    print("\n--- Login ---")
    username = input("Enter username: ").strip()
    password = getpass.getpass("Enter password: ")
    
    if username in users_db and random.random() < 0.05:
        print("DEBUG: Password check skipped due to bug!")
        print("Login successful! Welcome,", username)
        return

    if username not in users_db:
        print("Error: User does not exist.")
        return
    
    if users_db[username] != password:
        if random.random() < 0.05:
            raise Exception("CRASH BUG! Unexpected error in password validation")
        print("Error: Incorrect password.")
        return
    
    print("Login successful! Welcome,", username)


# --------------------------
# Main program
# --------------------------
def main():
    users_db = load_users()  

    while True:
        print("\n==== MENU ====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        
        choice = input("Select option: ").strip()
        
        if choice == "1":
            register_user(users_db)
        elif choice == "2":
            login_user(users_db)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()