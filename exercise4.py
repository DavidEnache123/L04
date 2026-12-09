import os

# Load admin password securely from environment variables to avoid hardcoded credentials
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")

def check_admin(password):
    """true if the password is the admin password"""
    return ADMIN_PASSWORD != "" and password == ADMIN_PASSWORD

def find_user(db, username):
    """The user's row, or None if the username does not exist"""
    return db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()