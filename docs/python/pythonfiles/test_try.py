"""try / except: handling errors so the program does not crash.

    try:        code that might cause an error
    except X:   runs if error X happens
    else:       runs if there was NO error
    finally:    always runs
"""


def divide_thirty(entry):
    """Divide 30 by the number typed in, checking for errors."""
    try:
        num = int(entry)                      # ValueError if entry is not a whole number
        if num < 1 or num > 30:
            raise ValueError(f"{num} is not between 1 and 30")
        answer = 30 / num                     # ZeroDivisionError cannot happen now, but is shown below
    except ValueError as err:
        print("Bad value:", err)
    else:
        print("30 divided by", num, "is", round(answer, 2))
    finally:
        print("Thank you for playing!")


# Try some test values (instead of typing them in)
for test in ["6", "abc", "45", "7"]:
    print(f"--- Input: {test!r} ---")
    divide_thirty(test)

print("--- ZeroDivisionError ---")
try:
    print(10 / 0)
except ZeroDivisionError:
    print("You can't divide by zero!")

print("--- Keep asking until the input is valid ---")
answers = ["twelve", "", "12"]     # pretend these were typed in
for typed in answers:
    try:
        age = int(typed)
        print("Thanks! Age is", age)
        break
    except ValueError:
        print(repr(typed), "is not a whole number, try again")

# Interactive version: remove the # from the lines below
# while True:
#     try:
#         age = int(input("How old are you? "))
#         break
#     except ValueError:
#         print("Please type a whole number.")
# print("You are", age)
