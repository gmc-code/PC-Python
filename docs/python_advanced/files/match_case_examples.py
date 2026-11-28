"""Match Case: worked examples from the match_case page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Day type
# ------------------------------------------------------------
print("\n=== Example 1: Day type ===")

def day_type(day):
    match day.lower():
        case "saturday" | "sunday":
            return "weekend"
        case "monday" | "tuesday" | "wednesday" | "thursday" | "friday":
            return "school day"
        case _:
            return "not a day"

for d in ["Saturday", "wednesday", "Funday"]:
    print(d, "->", day_type(d))


# ------------------------------------------------------------
# Example 2: HTTP status codes
# ------------------------------------------------------------
print("\n=== Example 2: HTTP status codes ===")

def status_message(code):
    match code:
        case 200:
            return "OK"
        case 301 | 302:
            return "Moved"
        case 404:
            return "Not found"
        case n if 500 <= n < 600:
            return "Server error"
        case _:
            return "Unknown"

for c in [200, 302, 404, 503, 999]:
    print(c, status_message(c))


# ------------------------------------------------------------
# Example 3: Grading with guards
# ------------------------------------------------------------
print("\n=== Example 3: Grading with guards ===")

def grade(mark):
    match mark:
        case m if m >= 85:
            return "A"
        case m if m >= 70:
            return "B"
        case m if m >= 50:
            return "C"
        case _:
            return "D"

print([grade(m) for m in [92, 74, 51, 30]])


# ------------------------------------------------------------
# Example 4: A text adventure command parser
# ------------------------------------------------------------
print("\n=== Example 4: A text adventure command parser ===")

def command(text):
    match text.split():
        case ["look"]:
            return "You look around."
        case ["go", ("north" | "south" | "east" | "west") as direction]:
            return f"You walk {direction}."
        case ["get", item]:
            return f"You pick up the {item}."
        case ["drop", *items] if items:
            return f"You drop: {', '.join(items)}."
        case []:
            return "Please type a command."
        case _:
            return "I don't understand."

for t in ["look", "go west", "get torch", "drop key map", "", "fly"]:
    print(f"{t!r:15} {command(t)}")


# ------------------------------------------------------------
# Example 5: Where is the point?
# ------------------------------------------------------------
print("\n=== Example 5: Where is the point? ===")

def where(point):
    match point:
        case (0, 0):
            return "origin"
        case (0, y):
            return f"on the y-axis at y={y}"
        case (x, 0):
            return f"on the x-axis at x={x}"
        case (x, y) if x == y:
            return "on the line y = x"
        case (x, y):
            return f"at ({x}, {y})"

for p in [(0, 0), (0, 5), (3, 0), (4, 4), (2, 7)]:
    print(p, where(p))


# ------------------------------------------------------------
# Example 6: Matching dictionaries
# ------------------------------------------------------------
print("\n=== Example 6: Matching dictionaries ===")

def area(shape):
    match shape:
        case {"type": "square", "side": s}:
            return s * s
        case {"type": "rectangle", "w": w, "h": h}:
            return w * h
        case {"type": "circle", "r": r}:
            return round(3.14159 * r * r, 1)
        case _:
            return None

shapes = [
    {"type": "square", "side": 4},
    {"type": "rectangle", "w": 3, "h": 5, "colour": "red"},
    {"type": "circle", "r": 2},
    {"type": "triangle"},
]
for s in shapes:
    print(s["type"], area(s))


# ------------------------------------------------------------
# Example 7: Checking types
# ------------------------------------------------------------
print("\n=== Example 7: Checking types ===")

def describe(value):
    match value:
        case bool():
            return "a Boolean"
        case int(n) if n < 0:
            return "a negative whole number"
        case int():
            return "a whole number"
        case float():
            return "a decimal"
        case str() if value == "":
            return "an empty string"
        case str():
            return "some text"
        case list() | tuple():
            return f"a collection of {len(value)} items"
        case _:
            return "something else"

for v in [True, -4, 12, 2.5, "", "hi", [1, 2], {"a": 1}]:
    print(repr(v), "is", describe(v))


# ------------------------------------------------------------
# Example 8: if-elif vs match-case
# ------------------------------------------------------------
print("\n=== Example 8: if-elif vs match-case ===")

choice = "s"

# if-elif version
if choice == "r" or choice == "rock":
    print("if-elif: rock")
elif choice == "p" or choice == "paper":
    print("if-elif: paper")
elif choice == "s" or choice == "scissors":
    print("if-elif: scissors")
else:
    print("if-elif: invalid")

# match-case version
match choice:
    case "r" | "rock":
        print("match: rock")
    case "p" | "paper":
        print("match: paper")
    case "s" | "scissors":
        print("match: scissors")
    case _:
        print("match: invalid")
