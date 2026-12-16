import bcrypt
import sqlite3


def hash_password(password: str):
    binary_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(binary_password, salt)
    return hashed.decode("utf-8")


def is_valid_password(password: str, hashed: str):
    check_password = bcrypt.checkpw(
        password.encode("utf-8"),
        hashed.encode("utf-8"),
    )
    return check_password


def add_user_to_db(conn, username, hash):
    curr = conn.cursor()
    curr.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, hash))
    conn.commit()
    print(f"User {username} added to the database.")


def register_user(conn, username, password):
    if not username or not password:
        return False, "Username and password cannot be empty"
    hashed = hash_password(password)
    try:
        add_user_to_db(conn, username, hashed)
        return True, "Registered, you can login now"
    except sqlite3.IntegrityError:
        return False, "Username already exists"


def get_user_from_db(conn, username):
    curr = conn.cursor()
    curr.execute("SELECT * FROM users WHERE username = ?", (username,))
    return curr.fetchone()


def login_user(conn, username: str, password):
    user = get_user_from_db(conn, username)
    if user is None:
        return False, "Wrong username or password"
    _, _, user_hash = user
    if is_valid_password(password, user_hash):
        return True, "Welcome back!"
    return False, "Wrong username or password"
