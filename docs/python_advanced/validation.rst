==========================
Validation
==========================

| The examples below are for existence, type and range validation.

Syntax Summary
--------------

| **Validation** checks that input data is sensible **before** the program uses it.
| It cannot tell if data is *true* (someone could type the wrong age), only that it is *reasonable*.

.. list-table:: Types of validation check
    :widths: 22 38 40
    :header-rows: 1

    *   - **Check**
        - **Question it asks**
        - **Python example**
    *   - Existence (presence)
        - Was anything entered?
        - ``if text.strip() == "":``
    *   - Type
        - Is it the right kind of data?
        - ``text.isdigit()`` or ``try: int(text)``
    *   - Range
        - Is the number between limits?
        - ``if 0 <= age <= 120:``
    *   - Length
        - Is it too short or too long?
        - ``if 8 <= len(password) <= 20:``
    *   - Format (pattern)
        - Does it look right?
        - ``"@" in email`` or ``code[:2].isalpha()``
    *   - Lookup (list)
        - Is it one of the allowed values?
        - ``if size in ["S", "M", "L"]:``
    *   - Consistency
        - Do two values agree?
        - ``if end_date > start_date:``

.. list-table:: Useful tools
    :widths: 36 34 30
    :header-rows: 1

    *   - **Syntax**
        - **Example**
        - **Result**
    *   - ``s.strip()``
        - ``"  13 ".strip()``
        - ``"13"``
    *   - ``s.isdigit()``
        - ``"13".isdigit()``, ``"-3".isdigit()``
        - ``True``, ``False``
    *   - ``s.isalpha()``
        - ``"Ava".isalpha()``
        - ``True``
    *   - ``s.isalnum()``
        - ``"abc123".isalnum()``
        - ``True``
    *   - ``try`` / ``except ValueError``
        - ``float("2.5")``
        - handles decimals and negatives that ``isdigit()`` rejects
    *   - ``while True:`` + ``break``
        - repeat until valid
        - keeps asking the user
    *   - ``raise ValueError("msg")``
        - inside a function
        - reports invalid data to the caller
    *   - Type hint
        - ``def f(age: int) -> bool:``
        - documents expected types (not enforced)
    *   - ``@dataclass``
        - ``class User:`` with ``name: str``
        - a class that stores typed fields
    *   - ``__post_init__``
        - checks inside a dataclass
        - validates when the object is made
    *   - Pydantic ``BaseModel``
        - ``Field(ge=0, le=120)``
        - automatic type and range checking

.. admonition:: Validation pattern
    :class: tip

    #. **Clean** the input (``strip()``, ``lower()``).
    #. Check **existence**, then **type**, then **range/length/format**, in that order.
    #. If a check fails, give a **clear message** that says how to fix it.
    #. Convert the text to the right type only **after** it has passed the type check.

----

Age validation
--------------------------------

| The code gets user input for an age.
| Then it tests for existence by first removing whitespace characters at the start and the end of the input string.
| Then is does a type check for integers.
| Then it does a range check to make sure the integer is between 0 and 120 inclusive.

Syntax:

.. py:function:: string.strip([chars])

    | chars (optional): A string specifying the set of characters to remove from both the beginning and the end of the original string.
    | If chars is not provided, it returns the string with spaces, tabs, newlines, etc. removed from the ends.

.. py:function:: string.isdigit()

    | Returns True if all characters are digits.
    | Returns False if the string is empty or contains non-digit characters (including signs, spaces, or decimal points).



.. code-block:: python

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

----

Type Hints
-------------

| Type hints (or annotations) in Python tell you — and tools like IDEs or linters — what types of arguments a function expects and what it returns.
| This improves readability, debugging, and helps prevent bugs.

Syntax:

.. py:function:: def function_name(arg1: Type1, arg2: Type2) -> ReturnType:

    | `def` declares a function in Python.
    | `function_name` is the name you give to your function.
    | `arg1` is the **name of the first parameter**, and `Type1` is the **expected type** of that parameter (e.g. `int`, `str`, `list`).
    | `arg2` is the second parameter, expected to be of type `Type2`.
    | `-> ReturnType` tells you (and the interpreter/tools) that the function **returns** a value of type `ReturnType` (e.g. `str`, `bool`, `None`).
    | `:` marks the start of the function body.


.. code-block:: python

    # with typing for clarity
    # --Optional[int]: This means the function might return an int or None (if validation fails).

    from typing import Optional

    def get_valid_age(age_input: str) -> Optional[int]:
        """Validates age input: existence, type, range."""
        age_input = age_input.strip()

        # Existence check
        if not age_input:
            print("Error: Age is required.")
            return None

        # Type check
        if not age_input.isdigit():
            print("Error: Age must be a number.")
            return None

        age = int(age_input)

        # Range check
        if not (0 <= age <= 120):
            print("Error: Age must be between 0 and 120.")
            return None

        return age

    # Example usage
    user_input: str = input("Enter your age: ")
    validated_age: Optional[int] = get_valid_age(user_input)

    if validated_age is not None:
        print(f"Validated age: {validated_age}")

----

Data classes
-----------------

| A dataclass in Python is a decorator (@dataclass) that automatically generates boilerplate code for classes that primarily store data — like __init__.

Instead of writing this:

.. code-block:: python

    class User:
        def __init__(self, name, age):
            self.name = name
            self.age = age

You can write this:

.. code-block:: python

    from dataclasses import dataclass

    @dataclass
    class User:
        name: str
        age: int

| Example using a dataclass:

.. code-block:: python

    from dataclasses import dataclass


    # Define the User dataclass
    @dataclass
    class User:
        name: str
        age: int


    # Function to validate and create a user from input
    def create_user(name_input: str, age_input: str) -> User:
        name = name_input.strip()
        if not name:
            raise ValueError("Name is required.")

        if not age_input.strip().isdigit():
            raise ValueError("Age must be a number.")

        age = int(age_input)
        if not (0 <= age <= 120):
            raise ValueError("Age must be between 0 and 120.")

        return User(name=name, age=age)


    # Function to create a default user (for testing/demo)
    def create_default_user() -> User:
        return User(name="Alice", age=25)


    # Main program
    if __name__ == "__main__":
        try:
            user = create_user(input("Enter name: "), input("Enter age: "))
            print(f"Created user from input: {user}")
        except ValueError as e:
            print("Validation error:", e)

        # Also create and print a default user
        default_user = create_default_user()
        print(f"Default user: {default_user}")


----

Extended dataclass
---------------------

The dataclass above can be extended using optional and default values.

.. code-block:: python

    from dataclasses import dataclass
    from typing import Optional

    @dataclass
    class User:
        name: str
        age: int
        email: Optional[str] = None
        is_active: bool = True

        def greet(self) -> str:
            """Return a greeting message."""
            status = "active" if self.is_active else "inactive"
            greeting = f"Hello, {self.name}! You are {self.age} years old and currently {status}."
            if self.email:
                greeting += f" We will contact you at {self.email}."
            else:
                greeting += f" We don't have your email address."
            return greeting


    # All fields provided
    user1 = User(name="Alice", age=30, email="alice@example.com", is_active=False)

    # Optional fields omitted
    user2 = User(name="Bob", age=22)

    print(user1.greet())
    # Output: Hello, Alice! You are 30 years old and currently active. We will contact you at alice@example.com.

    print(user2.greet())
    # Output: Hello, Bob! You are 22 years old and currently active. We don't have your email address.

----

Pydantic
--------------

| Pydantic is the most widely used data validation library for Python.
| Pydantic is useful where user data comes from an external source like a JSON file.

| A local json file to be validated is below.

.. code-block:: json

    [
    {
        "name": "  ",
        "age": 130
    },
    {
        "name": "Alice",
        "age": 25
    },
    {
        "name": "Bob",
        "age": 36
    }
    ]


| This Python script reads a list of user records from a JSON file and validates each one using a Pydantic model.
| The User model enforces that name is not blank and that age is an integer between 0 and 120.
| Invalid records are skipped with detailed validation errors saved to a log file.
| Valid users are collected and saved to a new JSON file called user_data_2_clean.json.
| The structure separates loading, validation, and saving for clarity and reusability.

.. code-block:: python

    import json
    from pydantic import BaseModel, Field, ValidationError, field_validator
    from typing import List

    class User(BaseModel):
        name: str
        age: int = Field(ge=0, le=120)

        @field_validator('name')
        def name_must_not_be_blank(cls, v: str) -> str:
            if not v.strip():
                raise ValueError("Name cannot be blank")
            return v.strip()


    def load_users_from_json(filepath: str, log_path: str) -> List[User]:
        with open(filepath, 'r') as f:
            raw_data = json.load(f)

        users = []
        with open(log_path, 'w') as log_file:
            for idx, record in enumerate(raw_data):
                try:
                    user = User(**record)
                    users.append(user)
                except ValidationError as e:
                    log_file.write(f"\nValidation error in record {idx + 1}:\n")
                    log_file.write(e.json(indent=2))
                    log_file.write("\n")
        return users


    def save_users_to_json(users: List[User], filepath: str) -> None:
        # Convert dataclass-like User objects to plain dicts
        with open(filepath, 'w') as f:
            json.dump([user.model_dump() for user in users], f, indent=2)
        print(f"\n Saved {len(users)} valid user(s) to {filepath}")

    # Main
    if __name__ == "__main__":
        users = load_users_from_json("user_data_2.json", "user_data_2_log.txt")

        print(f"\n Successfully loaded {len(users)} valid user(s):")
        for user in users:
            print(user)

        if users:
            save_users_to_json(users, "user_data_2_clean.json")
        else:
            print("No valid users to save. See 'user_data_2_log.txt' for details.")

----

Pydantic - student marks
-------------------------------

See: https://www.bugbytes.io/posts/introduction-to-pydantic/

See video at: https://www.youtube.com/watch?v=i4jespFbA1c

| This Python code processes student data from a JSON file (`student_marks.json`), validates it, and saves valid records.
| It defines a `Student` model using Pydantic, enforcing mark constraints and ensuring the average score exceeds 60%.
| The best subject for each student is determined based on the highest marks in Science, Maths, and English.
| Invalid students are logged with errors and saved in a separate log file (`student_marks_log.txt`).
| Valid students are saved to a new JSON file (`students.json`).
| The script also handles potential file and data errors like missing files or incorrect JSON format.


.. code-block:: python

    import json
    from pydantic import BaseModel, ValidationError, model_validator, confloat, conint
    from typing import Literal
    import logging

    # Predefined subjects
    SubjectType = Literal["Science", "Maths", "English"]

    # Load student data from the 'student_marks.json' file
    try:
        with open('student_marks.json', 'r') as f:
            raw_students = json.load(f)
    except FileNotFoundError:
        print("Error: The file 'student_marks.json' was not found.")
        raw_students = []
    except json.JSONDecodeError:
        print("Error: The file 'student_marks.json' is not valid JSON.")
        raw_students = []

    # Student model with restricted mark range and average check
    class Student(BaseModel):
        id: int
        name: str
        surname: str
        student_number: conint(ge=10000, le=99999)  # must be a 5-digit number
        science_marks: confloat(ge=0, le=100)
        maths_marks: confloat(ge=0, le=100)
        english_marks: confloat(ge=0, le=100)
        subject: SubjectType

        @model_validator(mode='before')
        def ensure_average_above_60(cls, values):
            marks = [
                values.get("science_marks"),
                values.get("maths_marks"),
                values.get("english_marks"),
            ]
            if any(m is None for m in marks):
                return values
            avg = sum(marks) / 3
            if avg <= 60:
                raise ValueError(f"Average marks must be over 60%. Got {avg:.2f}%.")
            return values

    # Function to determine the subject based on the highest marks
    def determine_best_subject(science_marks: float, maths_marks: float, english_marks: float) -> SubjectType:
        marks = {
            "Science": science_marks,
            "Maths": maths_marks,
            "English": english_marks
        }
        best_subject = max(marks, key=marks.get)  # Find the subject with the highest marks
        return best_subject

    # Set up logging for invalid students
    logging.basicConfig(filename='student_marks_log.txt', level=logging.ERROR)

    # Processing the students
    valid_students = []
    invalid_students = []

    for i, raw in enumerate(raw_students):
        raw["id"] = i + 1  # Assign a unique ID to each student
        # Determine the best subject based on highest marks
        raw["subject"] = determine_best_subject(
            raw["science_marks"], raw["maths_marks"], raw["english_marks"]
        )

        try:
            student = Student(**raw)  # Create Student model using raw data
            valid_students.append(student)
            print(f"✅ Valid: {student}")
        except ValidationError as e:
            invalid_students.append(raw)
            logging.error(f"Validation error for student {raw['name']} {raw.get('surname', '')}: {e}")

    # Save valid students to JSON
    if valid_students:
        with open("students.json", "w") as f:
            json.dump([s.model_dump() for s in valid_students], f, indent=2)
        print(f"\n📁 Saved {len(valid_students)} valid student(s) to 'students.json'")
    else:
        print("\n⚠️ No valid students to save.")

    # Save invalid students log
    if invalid_students:
        print(f"\n⚠️ Invalid students encountered. Check 'student_marks_log.txt' for details.")
    else:
        print("\n✅ No invalid students.")

----

More Worked Examples
--------------------

| Download all the worked examples on this page as one file: :download:`validation_examples.py <files/validation_examples.py>`

Example 1: A reusable age checker
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| A function that returns an error message, or an empty string when the input is valid, is easy to test.

.. code-block:: python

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

**Output:**

.. code-block:: text

    ''       -> Age is required.
    'abc'    -> Age must be a whole number.
    '-5'     -> Age must be a whole number.
    '150'    -> Age must be between 0 and 120.
    ' 13 '   -> valid


Example 2: Keep asking until valid
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    while True:
        text = input("Enter your age: ")
        error = check_age(text)
        if error == "":
            break
        print("Error:", error)
    age = int(text)
    print("Thanks, age", age, "accepted")

Example 3: Validating a decimal with try/except
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| ``isdigit()`` rejects ``"2.5"`` and ``"-3"``. ``float()`` with ``try`` accepts them.

.. code-block:: python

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

**Output:**

.. code-block:: text

    23.5 -> 23.5
    -4 -> -4.0
    hot -> Temperature must be a number.
    75 -> Temperature must be between -50 and 60.


Example 4: Password length and content checks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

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

**Output:**

.. code-block:: text

    cat -> needs at least 8 characters, a number, a capital letter
    sunshine1 -> needs a capital letter
    Sunshine1 -> OK


Example 5: Lookup and format checks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    def check_order(size, postcode):
        errors = []
        if size.upper() not in ["S", "M", "L", "XL"]:
            errors.append("size must be S, M, L or XL")
        if not (len(postcode) == 4 and postcode.isdigit()):
            errors.append("postcode must be 4 digits")
        return errors

    print(check_order("m", "3000"))
    print(check_order("XXL", "30a0"))

**Output:**

.. code-block:: text

    []
    ['size must be S, M, L or XL', 'postcode must be 4 digits']


Example 6: Email format check
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    def looks_like_email(email):
        email = email.strip()
        if email.count("@") != 1:
            return False
        name, domain = email.split("@")
        return len(name) > 0 and "." in domain and not domain.endswith(".")

    for e in ["ava@school.edu.au", "ava.school.edu.au", "ava@school", "@school.com"]:
        print(f"{e:20} {looks_like_email(e)}")

**Output:**

.. code-block:: text

    ava@school.edu.au    True
    ava.school.edu.au    False
    ava@school           False
    @school.com          False


Example 7: Validating inside a dataclass
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| ``__post_init__`` runs straight after a dataclass object is made, so it is a good place for checks.

.. code-block:: python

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

**Output:**

.. code-block:: text

    Student(name='Mia Nguyen', year=9)
    Error: Name is required
    Error: Year level must be 7 to 12


Example 8: Validating every row of data
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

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

**Output:**

.. code-block:: text

    Valid: ['Ava']
    Rejected: 3


.. admonition:: Common mistakes
    :class: warning

    - Converting with ``int()`` **before** checking the type, so the program crashes on bad input.
    - Forgetting ``strip()``, so ``" 13 "`` fails ``isdigit()``.
    - Using ``isdigit()`` for numbers that may be negative or decimal.
    - Type hints are **not** checked by Python when the program runs. ``def f(x: int)`` still accepts ``"hi"``.
    - Error messages that do not explain how to fix the problem.

----

Extra Practice
--------------

Fill in the code
~~~~~~~~~~~~~~~~

.. fillin::

    text = input("Age: ").@@strip@@()

    # Existence check
    if text == @@""@@:
        print("Required")
    # Type check
    elif not text.@@isdigit@@():
        print("Must be a number")
    # Range check
    elif not 0 <= @@int@@(text) <= 120:
        print("Out of range")
    else:
        print("Valid")

.. fillin::

    # Write the type of validation check: existence, type, range, length, format or lookup
    if name.strip() == "":                  # @@existence@@
    if not mark.isdigit():                  # @@type@@
    if not 1 <= rating <= 5:                # @@range@@
    if len(password) < 8:                   # @@length@@
    if "@" not in email:                    # @@format@@
    if size not in ["S", "M", "L"]:         # @@lookup@@

.. fillin::

    print("42".isdigit())       # @@True@@
    print("-4".isdigit())       # @@False@@
    print("4.5".isdigit())      # @@False@@
    print(" 7".isdigit())       # @@False@@
    print("Ava".isalpha())      # @@True@@

Code cloze
~~~~~~~~~~

.. cloze:: python
    :instructions: Drag the items into the gaps to complete the rating validator.
    :show-code:

    def get_rating(text):
        text = text.@@strip@@()
        @@try@@:
            rating = int(text)
        @@except@@ ValueError:
            return "Rating must be a whole number"
        if rating < 1 @@or@@ rating > 5:
            return "Rating must be 1 to 5"
        return f"Thanks for rating {rating}"

    print(get_rating(" 4 "), get_rating("ten"), get_rating("9"))

Code ordering
~~~~~~~~~~~~~

**Example 1:** Validate a year level with existence, type and range checks.

.. ordering::

    text = input("Year level: ").strip()
    if text == "":
        print("Year level is required")
    elif not text.isdigit():
        print("Year level must be a number")
    elif not 7 <= int(text) <= 12:
        print("Year level must be 7 to 12")
    else:
        print("Accepted")

----

**Example 2:** Keep asking until a valid number is entered.

.. ordering::

    while True:
        text = input("Quantity: ")
        if text.isdigit() and int(text) > 0:
            break
        print("Enter a whole number above 0")
    print("Ordering", text)

Extra multiple choice questions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        ``if 1 <= rating <= 5:`` is which type of check?

        [x] Range check | Correct!
        [ ] Existence check | Incorrect.
        [ ] Length check | Incorrect.
        [ ] Format check | Incorrect.


    .. multichoice::

        What does ``"-12".isdigit()`` return?

        [x] False | Correct! The minus sign is not a digit.
        [ ] True | Incorrect.
        [ ] -12 | Incorrect.
        [ ] Error | Incorrect.


    .. multichoice::

        Why should you call ``strip()`` before ``isdigit()``?

        [x] Spaces around the input would make isdigit() return False | Correct!
        [ ] strip() converts the text to a number | Incorrect.
        [ ] isdigit() only works on uppercase text | Incorrect.
        [ ] It makes the code run faster | Incorrect.


    .. multichoice::

        What can validation NOT guarantee?

        [x] That the data is true | Correct! It only checks that data is sensible.
        [ ] That a value is in range | Incorrect. Range checks do this.
        [ ] That something was entered | Incorrect. Existence checks do this.
        [ ] That a value is the right type | Incorrect. Type checks do this.


    .. multichoice::

        Which is the best way to validate a temperature like ``"-3.5"``?

        [x] ``try: float(text)`` with ``except ValueError`` | Correct!
        [ ] ``text.isdigit()`` | Incorrect. It rejects the minus sign and decimal point.
        [ ] ``int(text)`` with no checks | Incorrect. It crashes on decimals.
        [ ] ``len(text) > 0`` | Incorrect. That is only an existence check.


    .. multichoice::

        ``def f(age: int):`` is called with ``f("hello")``. What does Python do?

        [x] Runs it anyway; type hints are not enforced | Correct! Tools like linters or Pydantic can check them.
        [ ] Raises a TypeError straight away | Incorrect.
        [ ] Converts "hello" to an int | Incorrect.
        [ ] Refuses to start the program | Incorrect.


    .. multichoice::

        In a dataclass, where is the best place to put validation checks?

        [x] ``__post_init__`` | Correct! It runs straight after the object is made.
        [ ] ``__str__`` | Incorrect.
        [ ] In the type hints | Incorrect. Type hints do not check values.
        [ ] After every print | Incorrect.


    .. multichoice::

        ``if size not in ["S", "M", "L"]:`` is which type of check?

        [x] Lookup check | Correct!
        [ ] Range check | Incorrect.
        [ ] Type check | Incorrect.
        [ ] Length check | Incorrect.
