import os
import sqlite3
import subprocess

import pytest

import exercise4
from exercise4 import *


# bug report 1
import unittest
import sqlite3

class TestCheckAdmin(unittest.TestCase):
    def test_r1_check_admin_with_correct_password(self):
        # Test with correct password (should return True)
        self.assertTrue(check_admin("admin123"))
    
    def test_r1_check_admin_with_wrong_password(self):
        # Test with wrong password (should return False)
        self.assertFalse(check_admin("wrong_password"))
    
    def test_r1_check_admin_with_empty_password(self):
        # Test with empty string (should return False since password doesn't match)
        self.assertFalse(check_admin(""))
    
    def test_r1_check_admin_with_none_password(self):
        # Test with None (should return False)
        self.assertFalse(check_admin(None))

if __name__ == '__main__':
    unittest.main()


# bug report 2
import sqlite3
import os

# Mock environment variable to simulate admin password
os.environ["ADMIN_PASSWORD"] = "admin123"

def test_r2_find_user_sql_injection_vulnerable():
    # Setup in-memory database
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users (username TEXT, password TEXT)")
    db.execute("INSERT INTO users VALUES ('alice', 'pass123')")
    db.commit()
    
    # Test with a malicious username that should not execute SQL injection
    malicious_username = "'; DROP TABLE users; --"
    
    # Call the function with malicious input
    result = find_user(db, malicious_username)
    
    # Verify that the function does not drop the table or cause unintended behavior
    # The parameterized query should prevent SQL injection, so the table should remain intact
    # The result should be None since the malicious username doesn't exist
    assert result is None, "Function should return None for invalid or malicious username"
    
    # Verify that the table still exists by checking if we can query it
    # This confirms that the SQL injection did not execute
    cursor = db.execute("SELECT * FROM users WHERE username = 'alice'")
    assert cursor.fetchone() is not None, "The table should still exist and contain valid data"
