# Bug reports for exercise3.py

Line: 3  
Problem: The function `average` divides by `len(numbers)`, which will cause a division by zero if the input list is empty. The docstring states that an empty list has an average of 0, but the current code fails for empty inputs.  
Example: `average([])` returns `ZeroDivisionError` instead of `0`.  
Fix: `return sum(numbers) / len(numbers) if numbers else 0`

Line: 8  
Problem: The function `first_word` uses `text.split()[0]`, which will raise an `IndexError` if the text is empty (i.e., `split()` returns an empty list). The docstring specifies that it should return `""` if the text is empty.  
Example: `first_word("")` returns `IndexError` instead of `""`.  
Fix: `return text.split()[0] if text.strip() else ""`

Line: 13  
Problem: The function `percent` divides by `total`, which will cause a division by zero if `total` is 0. The docstring states that if `total` is 0, the result is 0.  
Example: `percent(5, 0)` returns `ZeroDivisionError` instead of `0`.  
Fix: `return part / total * 100 if total != 0 else 0`
