import hashlib
import getpass

# Demo credentials
USERNAME = "admin"

# Store a SHA-256 hash instead of the plain-text password
PASSWORD_HASH = hashlib.sha256("CodeAlpha@2026".encode()).hexdigest()


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def login():
    max_attempts = 3

    for attempt in range(max_attempts):
        username = input("Enter username: ")
        password = getpass.getpass("Enter password: ")

        if username == USERNAME and hash_password(password) == PASSWORD_HASH:
            print("Login successful!")
            return

        remaining = max_attempts - attempt - 1

        if remaining > 0:
            print(f"Invalid username or password. Attempts remaining: {remaining}")
        else:
            print("Too many failed attempts. Access denied.")


login()