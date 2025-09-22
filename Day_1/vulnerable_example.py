# vulnerable_examples.py - Learning Security by Breaking Things

# VULNERABILITY 1: Hardcoded Password
# BAD: Password visible to anyone reading code
database_password = "super_secret_123"
api_key = "sk-1234567890abcdef"

print(f"Connecting with password: {database_password}")

# VULNERABILITY 2: Command Injection  
# BAD: User input goes directly to system command
import os

def run_command(user_input):
    # What if user_input is: "hello; rm -rf /" ?
    # This would delete your entire computer!
    command = f"echo {user_input}"
    os.system(command)

# Test it (SAFE - just prints text)
run_command("Hello World")

# VULNERABILITY 3: SQL Injection Pattern
# BAD: User input goes directly into database query
def search_user(username):
    # What if username is: "admin' OR '1'='1" ?
    # This would return all users instead of just admin!
    query = f"SELECT * FROM users WHERE username = '{username}'"
    print(f"Would run SQL: {query}")

# Test it
search_user("admin")
search_user("admin' OR '1'='1")  # See how this breaks it!

# VULNERABILITY 4: Using eval() 
# BAD: eval runs ANY Python code user provides
def calculate(expression):
    # What if expression is: "__import__('os').system('rm -rf /')" ?
    # This would run system commands!
    return eval(expression)

# Test it (SAFE examples)
print("2+2 =", calculate("2+2"))
print("Don't try this with dangerous code!")
