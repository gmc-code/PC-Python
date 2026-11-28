"""Classes: worked examples from the classes page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: A Student class
# ------------------------------------------------------------
print("\n=== Example 1: A Student class ===")

class Student:
    def __init__(self, name, year):
        self.name = name
        self.year = year
        self.marks = []

    def add_mark(self, mark):
        self.marks.append(mark)

    def average(self):
        if len(self.marks) == 0:
            return 0
        return sum(self.marks) / len(self.marks)

ava = Student("Ava", 8)
ava.add_mark(80)
ava.add_mark(90)
print(ava.name, "Year", ava.year)
print("Average:", ava.average())


# ------------------------------------------------------------
# Example 2: Each object has its own attributes
# ------------------------------------------------------------
print("\n=== Example 2: Each object has its own attributes ===")

class Counter:
    def __init__(self):
        self.count = 0

    def click(self):
        self.count += 1

a = Counter()
b = Counter()
a.click()
a.click()
b.click()
print(a.count, b.count)


# ------------------------------------------------------------
# Example 3: __str__ for nice printing
# ------------------------------------------------------------
print("\n=== Example 3: __str__ for nice printing ===")

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"'{self.title}' by {self.author}"

book = Book("Holes", "Louis Sachar")
print(book)


# ------------------------------------------------------------
# Example 4: A bank account with rules
# ------------------------------------------------------------
print("\n=== Example 4: A bank account with rules ===")

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough money!")
        else:
            self.balance -= amount

acc = BankAccount("Leo", 50)
acc.deposit(20)
acc.withdraw(100)
acc.withdraw(30)
print(acc.owner, acc.balance)


# ------------------------------------------------------------
# Example 5: A list of objects
# ------------------------------------------------------------
print("\n=== Example 5: A list of objects ===")

class Planet:
    def __init__(self, name, moons):
        self.name = name
        self.moons = moons

planets = [Planet("Earth", 1), Planet("Mars", 2), Planet("Jupiter", 95)]
for p in planets:
    print(f"{p.name} has {p.moons} moon(s)")

most = max(planets, key=lambda p: p.moons)
print("Most moons:", most.name)


# ------------------------------------------------------------
# Example 6: Inheritance and super()
# ------------------------------------------------------------
print("\n=== Example 6: Inheritance and super() ===")

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def introduce(self):
        return f"I am {self.name} and I say {self.speak()}"

class Cat(Animal):
    def speak(self):
        return "meow"

class Parrot(Animal):
    def __init__(self, name, word):
        super().__init__(name)
        self.word = word

    def speak(self):
        return self.word

for pet in [Cat("Tom"), Parrot("Polly", "hello")]:
    print(pet.introduce())
