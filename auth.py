import hashlib
from db import cursor, conn

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password, role):
    try:
        cursor.execute(
            "INSERT INTO users (username, hashed_password, role) VALUES (%s, %s, %s)",
            (username, hash_password(password), role)
        )
        conn.commit()
        return True
    except:
        return False

def login_user(username, password):
    cursor.execute(
        "SELECT role FROM users WHERE username=%s AND hashed_password=%s",
        (username, hash_password(password))
    )
    return cursor.fetchone()
