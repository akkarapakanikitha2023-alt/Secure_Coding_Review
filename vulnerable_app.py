import sqlite3

USERNAME = "admin"
PASSWORD = "admin123"

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"

    cursor.execute(query)

    user = cursor.fetchone()

    if user:
        print("Login successful!")
    else:
        print("Invalid username or password.")

    conn.close()


def register():
    username = input("Enter username: ")
    password = input("Enter password: ")

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    query = "INSERT INTO users VALUES ('" + username + "', '" + password + "')"

    cursor.execute(query)
    conn.commit()

    print("Registration successful.")

    conn.close()


login()