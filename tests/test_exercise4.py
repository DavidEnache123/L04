import os
import sqlite3
import subprocess

import pytest

import exercise4
from exercise4 import *


# bug report 1
def test_r1_check_admin_logic():
    # Test that check_admin returns True only when password matches ADMIN_PASSWORD
    assert check_admin("admin123") is True
    assert check_admin("wrong_password") is False
    assert check_admin("") is False
    assert check_admin("another_password") is False


# bug report 2
import sqlite3

def test_r2_find_user_sql_injection_vulnerable():
    # Setup in-memory database with a test user
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users (username TEXT, password TEXT)")
    db.execute("INSERT INTO users VALUES ('alice', 'pass123')")
    db.commit()
    
    # Test with a malicious username that should not execute SQL injection
    malicious_username = "'; DROP TABLE users; --"
    
    # The function should use parameterized queries (which it does in the provided code)
    # So this test is actually verifying the correct implementation
    # Since the provided code already uses parameterized queries with "?", it's safe
    
    # However, the bug report claims the function is vulnerable - but the code shows it's actually safe
    # Therefore, this test confirms that the function is correctly using parameterized queries
    
    result = find_user(db, malicious_username)
    
    # The result should be None because the username doesn't exist in the database
    # The parameterized query safely prevents SQL injection
    assert result is None
