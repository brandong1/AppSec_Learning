# secure_examples.py - Learning Security by Fixing Things

# FIX 1: Use Environment Variables for Secrets
import os

# SECURE: Get password from environment, not code
database_password = os.getenv('DATABASE_PASSWORD', 'default_dev_password')
api_key = os.getenv('API_KEY', 'default_dev_key')

print(f"Password source: {'environment' if 'DATABASE_PASSWORD' in os.environ else 'default'}")

# FIX 2: Use Safe Command Execution
import subprocess

def run_command_safe(user_input):
    # SECURE: Use subprocess with list (can't inject commands)
    try:
        # subprocess.run with list prevents command injection
        result = subprocess.run(['echo', user_input], capture_output=True, text=True)
        print(f"Safe output: {result.stdout.strip()}")
    except Exception as e:
        print(f"Error: {e}")

# Test it
run_command_safe("Hello World")
run_command_safe("hello; rm -rf /")  # This is now safe!

# FIX 3: Use Parameterized Queries
def search_user_safe(username):
    # SECURE: SQL and data are separated (this is the pattern, not real SQL)
    query = "SELECT * FROM users WHERE username = ?"
    parameters = [username]
    print(f"Safe SQL: {query}")
    print(f"Parameters: {parameters}")

# Test it  
search_user_safe("admin")
search_user_safe("admin' OR '1'='1")  # Now this is just search text!

# FIX 4: Safe Expression Evaluation
import ast

def calculate_safe(expression):
    # SECURE: ast.literal_eval only allows safe expressions
    try:
        # Only allows numbers, strings, lists, etc. NO code execution
        return ast.literal_eval(expression)
    except (ValueError, SyntaxError):
        return "Invalid expression - only numbers and basic math allowed"

# Test it
print("Safe 2+2 =", calculate_safe("2+2"))  
print("Dangerous code blocked:", calculate_safe("__import__('os').system('ls')"))
