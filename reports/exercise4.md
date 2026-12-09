# Bug reports for exercise4.py

Line: 7
Problem: The function `check_admin` checks if `ADMIN_PASSWORD != ""` which is always true since `ADMIN_PASSWORD` is defined as "admin123", a non-empty string. This condition is redundant and incorrect because the function should return `True` if the password matches `ADMIN_PASSWORD`, not if it's non-empty. The logic is flawed — it does not actually verify the password value, only that the admin password is not empty.  
Example: `check_admin("wrong_password")` returns `False` (correct), but `check_admin("wrong_password")` should return `False` — the issue is not in this example, but the logic is fundamentally broken: it fails to compare the password to the admin password. The condition `ADMIN_PASSWORD != ""` is irrelevant and should be removed.  
Fix: `return password == ADMIN_PASSWORD`

Line: 14
Problem: The function `find_user` uses string formatting to directly insert the username into a SQL query without escaping, which makes it vulnerable to SQL injection attacks. While not a logic error per se, it violates secure coding practices and could lead to unexpected behavior or data breaches. The docstring says it returns the user's row or None, but it does not guarantee safety or correctness in edge cases (e.g., if the username contains quotes or special characters).  
Example: If `username = "'; DROP TABLE users; --"`, the query becomes `SELECT * FROM users WHERE username = '''; DROP TABLE users; --'`, which could drop the users table.  
Fix: Use parameterized queries instead, e.g., `db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()`
