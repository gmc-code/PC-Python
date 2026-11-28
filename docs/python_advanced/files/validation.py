"""Age validation: existence, type and range checks.

1. strip() removes spaces, then an empty string means nothing was entered (existence).
2. isdigit() checks that only digits were typed (type).
3. 0 <= age <= 120 checks the value is realistic (range).
"""

age_input = input("Enter your age: ").strip()

if age_input == "":
    print("Error: Age is required.")
elif not age_input.isdigit():
    print("Error: Age must be a number.")
else:
    age = int(age_input)
    if 0 <= age <= 120:
        print(f"Age accepted: {age}")
    else:
        print("Error: Age must be between 0 and 120.")
