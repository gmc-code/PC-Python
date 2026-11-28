"""Validation: worked examples from the validation page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: A reusable age checker
# ------------------------------------------------------------
print("\n=== Example 1: A reusable age checker ===")

def check_age(text):
    text = text.strip()
    if text == "":
        return "Age is required."
    if not text.isdigit():
        return "Age must be a whole number."
    age = int(text)
    if not 0 <= age <= 120:
        return "Age must be between 0 and 120."
    return ""

for test in ["", "abc", "-5", "150", " 13 "]:
    message = check_age(test)
    print(f"{test!r:8} -> {message or 'valid'}")


# ------------------------------------------------------------
# Example 3: Validating a decimal with try/except
# ------------------------------------------------------------
print("\n=== Example 3: Validating a decimal with try/except ===")

def read_temperature(text):
    try:
        temp = float(text)
    except ValueError:
        return None, "Temperature must be a number."
    if not -50 <= temp <= 60:
        return None, "Temperature must be between -50 and 60."
    return temp, ""

for t in ["23.5", "-4", "hot", "75"]:
    value, error = read_temperature(t)
    print(t, "->", value if error == "" else error)


# ------------------------------------------------------------
# Example 4: Password length and content checks
# ------------------------------------------------------------
print("\n=== Example 4: Password length and content checks ===")

def password_problems(pw):
    problems = []
    if len(pw) < 8:
        problems.append("at least 8 characters")
    if not any(ch.isdigit() for ch in pw):
        problems.append("a number")
    if not any(ch.isupper() for ch in pw):
        problems.append("a capital letter")
    return problems

for pw in ["cat", "sunshine1", "Sunshine1"]:
    p = password_problems(pw)
    print(pw, "->", "OK" if not p else "needs " + ", ".join(p))


# ------------------------------------------------------------
# Example 5: Lookup and format checks
# ------------------------------------------------------------
print("\n=== Example 5: Lookup and format checks ===")

def check_order(size, postcode):
    errors = []
    if size.upper() not in ["S", "M", "L", "XL"]:
        errors.append("size must be S, M, L or XL")
    if not (len(postcode) == 4 and postcode.isdigit()):
        errors.append("postcode must be 4 digits")
    return errors

print(check_order("m", "3000"))
print(check_order("XXL", "30a0"))


# ------------------------------------------------------------
# Example 6: Email format check
# ------------------------------------------------------------
print("\n=== Example 6: Email format check ===")

def looks_like_email(email):
    email = email.strip()
    if email.count("@") != 1:
        return False
    name, domain = email.split("@")
    return len(name) > 0 and "." in domain and not domain.endswith(".")

for e in ["ava@school.edu.au", "ava.school.edu.au", "ava@school", "@school.com"]:
    print(f"{e:20} {looks_like_email(e)}")


# ------------------------------------------------------------
# Example 7: Validating inside a dataclass
# ------------------------------------------------------------
print("\n=== Example 7: Validating inside a dataclass ===")

from dataclasses import dataclass

@dataclass
class Student:
    name: str
    year: int

    def __post_init__(self):
        self.name = self.name.strip().title()
        if self.name == "":
            raise ValueError("Name is required")
        if not 7 <= self.year <= 12:
            raise ValueError("Year level must be 7 to 12")

print(Student("  mia nguyen ", 9))
for name, year in [("", 8), ("Leo", 3)]:
    try:
        Student(name, year)
    except ValueError as e:
        print("Error:", e)


# ------------------------------------------------------------
# Example 8: Validating every row of data
# ------------------------------------------------------------
print("\n=== Example 8: Validating every row of data ===")

rows = [
    {"name": "Ava", "mark": "87"},
    {"name": "", "mark": "70"},
    {"name": "Ben", "mark": "ninety"},
    {"name": "Cara", "mark": "105"},
]

valid, rejected = [], []
for row in rows:
    mark = row["mark"]
    if row["name"] and mark.isdigit() and 0 <= int(mark) <= 100:
        valid.append(row)
    else:
        rejected.append(row)

print("Valid:", [r["name"] for r in valid])
print("Rejected:", len(rejected))
