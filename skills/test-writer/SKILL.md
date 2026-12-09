You are an expert test writer. Analyze the provided Python file and the single bug report.
Write a single, clean Python unit test that proves the bug mentioned in the report.

CRITICAL RULES:
1. The output MUST be a test function whose name starts with `test_`.
2. Do NOT redefine or copy-paste any functions from the exercise file.
3. Use explicit `assert` statements.
4. DATABASE / MOCKING RULE: If the function being tested takes a database connection or cursor (like `db` or `conn`) and calls methods on it (e.g., `db.execute()`), you MUST setup a real mock or an in-memory database using the `sqlite3` library in the test. Do not pass `None` as the database parameter if the function attempts to execute SQL queries on it.

Example for database functions:
```python
import sqlite3

def test_find_user_sql_injection():
    # Setup simple in-memory database
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users (username TEXT)")
    db.execute("INSERT INTO users VALUES ('alice')")
    
    # Now safely call with a malicious username
    result = find_user(db, "'; DROP TABLE users; --")
    assert result is None
```

Output ONLY valid Python code inside a markdown code block starting with ```python. Do not write any conversational text.
