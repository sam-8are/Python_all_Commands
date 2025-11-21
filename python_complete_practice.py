"""
PYTHON COMPLETE PRACTICE FILE (BASIC TO ADVANCED)
Covers all major topics with examples.
"""

# 1. BASIC PRINTING
print("Hello, Python!")

# 2. VARIABLES & DATA TYPES
name = "Samruddhi"
age = 21
pi = 3.14
is_student = True

# 3. TYPE CASTING
x = int("10")
y = float("3.5")

4. INPUT
user_name = input("Enter name:")

# 5. CONDITIONAL STATEMENTS
if age > 18:
    print("Adult")
elif age == 18:
    print("Just 18")
else:
    print("Minor")

# 6. LOOPS
for i in range(5):
    print(i)

n = 5
while n > 0:
    print(n)
    n -= 1

# 7. LISTS
numbers = [1, 2, 3, 4]
numbers.append(5)
print(numbers)

# LIST COMPREHENSION
squares = [x*x for x in numbers]
print(squares)

# 8. TUPLES
coords = (10, 20)

# 9. SETS
unique_nums = {1, 2, 2, 3}

# 10. DICTIONARIES
data = {"name": "Sam", "age": 21}
print(data["name"])

# 11. FUNCTIONS
def greet(user):
    return f"Hello, {user}!"

print(greet("Sam"))

# LAMBDA
add = lambda a, b: a + b
print(add(3, 4))

# 12. *ARGS & **KWARGS
def show(*args, **kwargs):
    print(args)
    print(kwargs)

show(1, 2, 3, name="Sam")

# 13. MODULE IMPORTS
import math
print(math.sqrt(16))

# 14. FILE HANDLING
# Writing
with open("sample.txt", "w") as f:
    f.write("Hello File!")

# Reading
with open("sample.txt", "r") as f:
    print(f.read())

# 15. EXCEPTION HANDLING
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Done")

# 16. OBJECT-ORIENTED PROGRAMMING
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print(self.name, self.age)

p = Person("Samruddhi", 21)
p.show()

# INHERITANCE
class Student(Person):
    def __init__(self, name, age, roll):
        super().__init__(name, age)
        self.roll = roll

s = Student("Riya", 20, 101)
s.show()

# 17. POLYMORPHISM
class Bird:
    def sound(self):
        print("Chirp")

class Dog:
    def sound(self):
        print("Bark")

for obj in (Bird(), Dog()):
    obj.sound()

# 18. ENCAPSULATION
class Bank:
    def __init__(self):
        self.__balance = 1000

    def deposit(self, amt):
        self.__balance += amt
        return self.__balance

b = Bank()
print(b.deposit(500))

# 19. STATIC & CLASS METHODS
class MathOps:
    @staticmethod
    def add(a, b):
        return a + b

    @classmethod
    def identity(cls):
        return cls.__name__

print(MathOps.add(2, 3))
print(MathOps.identity())

# 20. GENERATORS
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for x in countdown(5):
    print(x)

# 21. DECORATORS
def log(func):
    def wrapper():
        print("Function is running...")
        func()
    return wrapper

@log
def hello():
    print("Hello!")

hello()

# 22. REGEX
import re
pattern = r"[A-Za-z]+"
print(re.findall(pattern, "Hello123Python"))

# 23. DATE & TIME
from datetime import datetime
dt = datetime.now()
print(dt.strftime("%d-%m-%Y %H:%M:%S"))

# 24. JSON
import json
sample = {"name": "Sam", "age": 21}
json_data = json.dumps(sample)
print(json_data)

# 25. VIRTUAL ENVIRONMENT (NOT EXECUTABLE)
"""
python -m venv env
source env/bin/activate  # Linux / Mac
env\Scripts\activate     # Windows
"""

# 26. OS MODULE
import os
print(os.getcwd())

# 27. RANDOM MODULE
import random
print(random.randint(1, 10))

# 28. MAP, FILTER, REDUCE
from functools import reduce
nums = [1, 2, 3, 4]
print(list(map(lambda x: x*x, nums)))
print(list(filter(lambda x: x%2==0, nums)))
print(reduce(lambda a,b: a+b, nums))

# 29. LIST, SET, DICT COMPREHENSIONS
list_comp = [x for x in range(10)]
set_comp = {x for x in range(5)}
dict_comp = {x: x*x for x in range(5)}

# 30. ADVANCED OOP — ABSTRACT CLASS
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14 * self.r * self.r

print(Circle(5).area())

# 31. MULTITHREADING
import threading
def task():
    print("Thread running")

thread = threading.Thread(target=task)
thread.start()
thread.join()

# 32. MULTIPROCESSING
from multiprocessing import Process
def run():
    print("Process running")

p = Process(target=run)
p.start()
p.join()

# 33. NUMPY EXAMPLE
import numpy as np
arr = np.array([1, 2, 3])
print(arr * 2)

# 34. PANDAS EXAMPLE
import pandas as pd
df = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
print(df)

# 35. MATPLOTLIB
import matplotlib.pyplot as plt
plt.plot([1, 2, 3], [4, 5, 6])
plt.title("Sample Plot")
plt.xlabel("X")
plt.ylabel("Y")
plt.show()

# 36. MACHINE LEARNING (SKLEARN)
from sklearn.linear_model import LinearRegression
model = LinearRegression()
X = [[1], [2], [3]]
y = [2, 4, 6]
model.fit(X, y)
print(model.predict([[4]]))

# 37. FAST API SAMPLE
"""
from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def home():
    return {"message": "Hello FastAPI"}
"""

# 38. FLASK SAMPLE
"""
from flask import Flask
app = Flask(__name__)
@app.route("/")
def home():
    return "Hello Flask"
"""

# 39. SQLITE EXAMPLE
import sqlite3
conn = sqlite3.connect("test.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users(name TEXT)")
cursor.execute("INSERT INTO users VALUES('Sam')")
conn.commit()


