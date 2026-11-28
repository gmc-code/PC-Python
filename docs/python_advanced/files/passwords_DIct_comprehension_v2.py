"""Make a nested dictionary of users with random passwords.

Each password has 2 capitals, 3 lowercase letters, 2 digits and 1 symbol from a smaller set, shuffled.
The output is different every time because the passwords are random.
"""
import string
import random

# Initial lists
ids = [1, 2, 3]
names = ["Alice", "Bob", "Charlie"]

# Define a smaller set of punctuation characters
small_punctuation_set = "!@#$%&*?"

# Function to generate a specific password
def generate_password():
    uppercase_letters = ''.join(random.choice(string.ascii_uppercase) for _ in range(2))
    lowercase_letters = ''.join(random.choice(string.ascii_lowercase) for _ in range(3))
    digits = ''.join(random.choice(string.digits) for _ in range(2))
    punctuation = random.choice(small_punctuation_set)
    password = uppercase_letters + lowercase_letters + digits + punctuation
    # Randomize the characters in the password
    password = ''.join(random.sample(password, len(password)))
    return password

# Version 1: build the nested dictionary with a for-loop
users = {}
for i in range(len(ids)):
    users[ids[i]] = {"Name": names[i], "Password": generate_password()}
print(users)

# Version 2: the same nested dictionary with a dictionary comprehension
users = {user_id: {"Name": name, "Password": generate_password()}
         for user_id, name in zip(ids, names)}
print(users)

# Print one user per line
for user_id, details in users.items():
    print(f"{user_id}: {details['Name']:<8} {details['Password']}")
