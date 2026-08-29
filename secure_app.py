import sqlite3
import getpass
import hashlib


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def create_database():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def register():
    username = input("Enter username: ").strip()
    password = getpass.getpass("Enter password: ")

    if not username or len(username) > 50:
        print("Invalid username.")
        return

    if len(password) < 8:
        print("Password must contain at least 8 characters.")
        return

    password_hash = hash_password(password)

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password_hash)
        )

        conn.commit()
        print("Registration successful.")

    except sqlite3.IntegrityError:
        print("Username already exists.")

    finally:
        conn.close()


def login():
    username = input("Enter username: ").strip()
    password = getpass.getpass("Enter password: ")

    if not username or len(username) > 50:
        print("Invalid username.")
        return

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password FROM users WHERE username = ?",
        (username,)
    )

    user = cursor.fetchone()

    if user and user[0] == hash_password(password):
        print("Login successful!")
    else:
        print("Invalid username or password.")

    conn.close()


create_database()

print("\n===== SECURE LOGIN APPLICATION =====")
print("1. Register")
print("2. Login")
print("3. Exit")

choice = input("Choose an option: ")

if choice == "1":
    register()
elif choice == "2":
    login()
elif choice == "3":
    print("Goodbye!")
else:
    print("Invalid option.")