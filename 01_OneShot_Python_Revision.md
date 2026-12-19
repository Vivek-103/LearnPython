# Python One-Shot Revision

## 1. Purpose

This guide is a revision of the Python topics in this repository.

Use the sections in this order:

1. Introduction
2. Operators
3. Conditional statements
4. Loops
5. Functions
6. Data structures
7. Exception handling
8. File handling
9. Object-oriented programming
10. NumPy
11. Pandas
12. Data visualization

## ASD-STE100 writing rules

The learning text uses these rules:

- Use one idea in each sentence.
- Use short sentences.
- Use active verbs.
- Use the same word for the same meaning.
- Define a new term before you use it.
- Put commands and code in code blocks.
- Use examples after each rule.

## 2. Local setup

### 2.1 Install Python

Use Python 3.10 or a later version.

Check Python:

```bash
python --version
```

On some systems, use `python3`:

```bash
python3 --version
```

Check pip:

```bash
python -m pip --version
```

### 2.2 Recommended packages

Install the data packages when needed:

```bash
python -m pip install notebook numpy pandas matplotlib seaborn plotly cufflinks
```

### 2.3 Run code

Run a Python file:

```bash
python hello.py
```

Start Jupyter Notebook:

```bash
jupyter notebook
```

Open a notebook in its folder. For example:

```bash
cd Loops
jupyter notebook main.ipynb
```

## 3. Introduction

### 3.1 Print output

The `print()` function shows text or values on the screen.

```python
print("Hello, World!")
print("Name:", "Vivek")
print(10 + 5)
```

Expected output:

```text
Hello, World!
Name: Vivek
15
```

### 3.2 Comments

A comment explains code. Python does not run a comment.

```python
# This is a single-line comment.
name = "Vivek"

"""
This is a multi-line string.
You can use it as a comment in a script.
"""
```

Use comments for important reasons. Do not repeat the code in a comment.

### 3.3 Variables

A variable stores a value.

```python
name = "Vivek"
age = 20
height = 5.8
is_student = True

print(name, age, height, is_student)
```

Rules for variable names:

- Start with a letter or `_`.
- Use letters, numbers, and `_`.
- Do not use a Python keyword.
- Use lowercase letters and underscores for readability.

Valid:

```python
student_name = "Asha"
marks1 = 85
```

Invalid:

```python
2marks = 85
student-name = "Asha"
```

### 3.4 Data types

Python uses these common data types:

| Data type | Example | Purpose |
|---|---|---|
| `int` | `10` | Stores a whole number |
| `float` | `10.5` | Stores a decimal number |
| `str` | `"Python"` | Stores text |
| `bool` | `True` | Stores True or False |
| `list` | `[1, 2, 3]` | Stores ordered, changeable items |
| `tuple` | `(1, 2, 3)` | Stores ordered, unchangeable items |
| `set` | `{1, 2, 3}` | Stores unique items |
| `dict` | `{"name": "Asha"}` | Stores key-value pairs |

```python
print(type(10))
print(type(10.5))
print(type("Python"))
print(type(True))
```

### 3.5 Input and output

`input()` reads text from the keyboard.

```python
name = input("Enter your name: ")
print("Welcome,", name)
```

Convert input to the required type:

```python
age = int(input("Enter your age: "))
height = float(input("Enter your height: "))

print(type(age))
print(type(height))
```

### 3.6 Strings

A string stores text.

```python
text = "Python"

print(text[0])       # P
print(text[-1])      # n
print(text[0:3])     # Pyt
print(len(text))     # 6
```

Common string methods:

```python
name = "  vivek  "

print(name.upper())
print(name.lower())
print(name.strip())
print(name.replace("vivek", "Python"))
print("a,b,c".split(","))
```

### 3.7 F-string

An f-string adds variable values to text.

```python
name = "Asha"
marks = 92

print(f"{name} scored {marks} marks.")
```

### 3.8 Type conversion

Use a constructor to change a value to another type.

```python
number = int("25")
decimal = float("3.5")
text = str(100)

print(number, decimal, text)
```

## 4. Operators

An operator acts on one or more values.

### 4.1 Arithmetic operators

| Operator | Example | Result |
|---|---|---|
| `+` | `10 + 3` | `13` |
| `-` | `10 - 3` | `7` |
| `*` | `10 * 3` | `30` |
| `/` | `10 / 3` | `3.333` |
| `//` | `10 // 3` | `3` |
| `%` | `10 % 3` | `1` |
| `**` | `10 ** 3` | `1000` |

```python
print(10 / 3)
print(10 // 3)
print(10 % 3)
print(2 ** 5)
```

### 4.2 Assignment operators

```python
x = 10
x += 5
x *= 2

print(x)
```

### 4.3 Comparison operators

```python
a = 10
b = 20

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)
```

### 4.4 Logical operators

| Operator | Result |
|---|---|
| `and` | True if both parts are True |
| `or` | True if at least one part is True |
| `not` | Changes True to False or False to True |

```python
age = 20
has_id = True

print(age >= 18 and has_id)
print(age < 18 or has_id)
print(not has_id)
```

## 5. Conditional statements

A conditional statement runs code when a condition is True.

### 5.1 `if`

```python
age = int(input("Enter age: "))

if age >= 18:
    print("You can vote.")
```

### 5.2 `if` and `else`

```python
number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

### 5.3 `if`, `elif`, and `else`

```python
marks = int(input("Enter marks: "))

if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 60:
    grade = "C"
else:
    grade = "Fail"

print("Grade:", grade)
```

### 5.4 Nested conditions

```python
age = 20
has_ticket = True

if age >= 18:
    if has_ticket:
        print("Entry allowed")
    else:
        print("Buy a ticket")
else:
    print("Entry not allowed")
```

### 5.5 Leap year

```python
year = int(input("Enter year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")
```

## 6. Loops

A loop repeats a block of code.

### 6.1 `for` loop

`range(start, stop, step)` includes `start`.
It does not include `stop`.

```python
for number in range(1, 6):
    print(number)
```

Reverse range:

```python
for number in range(5, 0, -1):
    print(number)
```

### 6.2 Loop through a list

```python
scores = [70, 85, 92, 67]

for score in scores:
    print(score)
```

### 6.3 `while` loop

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

### 6.4 `break`

`break` stops the loop.

```python
for number in range(1, 11):
    if number == 5:
        break
    print(number)
```

### 6.5 `continue`

`continue` skips the current loop cycle.

```python
for number in range(1, 6):
    if number == 3:
        continue
    print(number)
```

### 6.6 Nested loop

```python
for row in range(1, 4):
    for column in range(1, 4):
        print(row, column)
```

### 6.7 Multiplication table

```python
number = int(input("Enter a number: "))

for i in range(1, 11):
    print(number, "*", i, "=", number * i)
```

## 7. Functions

A function stores code for repeated use.

### 7.1 Function without parameters

```python
def greet():
    print("Hello!")

greet()
greet()
```

### 7.2 Function with parameters

```python
def greet(name):
    print(f"Hello, {name}!")

greet("Vivek")
greet("Asha")
```

### 7.3 Default parameter

```python
def greet(name="Python learner"):
    print(f"Hello, {name}!")

greet()
greet("Vivek")
```

### 7.4 Return value

`return` sends a value to the function caller.

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

### 7.5 Palindrome

```python
def is_palindrome(text):
    normalized = text.lower().replace(" ", "")
    return normalized == normalized[::-1]

print(is_palindrome("SOS"))
print(is_palindrome("Hello"))
```

### 7.6 `*args`

`*args` accepts multiple positional values.

```python
def total(*values):
    return sum(values)

print(total(10, 20, 30))
```

### 7.7 `**kwargs`

`**kwargs` accepts multiple named values.

```python
def show_details(**details):
    for key, value in details.items():
        print(key, ":", value)

show_details(name="Asha", age=20)
```

### 7.8 Lambda function

A lambda function is a short anonymous function.

```python
double = lambda number: number * 2
print(double(5))
```

### 7.9 `map()` and `filter()`

```python
numbers = [1, 2, 3, 4, 5]

doubled = list(map(lambda x: x * 2, numbers))
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print(doubled)
print(even_numbers)
```

## 8. Data structures

A data structure holds multiple values.

### 8.1 List

A list is ordered and changeable.

```python
numbers = [12, 36, 14, 19, 6]

print(numbers[0])
print(numbers[-1])

numbers.append(23)
numbers.insert(1, 100)
numbers.remove(14)
numbers.sort()

print(numbers)
```

Common list operations:

```python
numbers = [12, 13, 43, 55, 7]

print(len(numbers))
print(sum(numbers))
print(max(numbers))
print(min(numbers))
print(sorted(numbers))
```

List comprehension:

```python
squares = [x ** 2 for x in range(1, 6)]
print(squares)
```

### 8.2 Tuple

A tuple is ordered and cannot change after creation.

```python
coordinates = (10, 20)
x, y = coordinates

print(x)
print(y)
print(coordinates.count(10))
print(coordinates.index(20))
```

### 8.3 Set

A set stores unique values.

```python
a = {1, 2, 3, 4}
b = {4, 5, 6, 7}

print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b))
```

Set methods change the set:

```python
values = {1, 2, 3}

values.add(4)
values.remove(2)

print(values)
```

### 8.4 Dictionary

A dictionary stores value for a key.

```python
student = {
    "name": "Asha",
    "age": 20,
    "marks": 92
}

print(student["name"])
print(student.get("email", "Not available"))

student["course"] = "Python"
student["marks"] = 95

print(student)
```

Loop through a dictionary:

```python
student = {"Asha": 92, "Vivek": 88}

for name, marks in student.items():
    print(name, marks)
```

Dictionary merge:

```python
a = {"Asha": 92}
b = {"Vivek": 88}

a.update(b)
print(a)
```

## 9. Exception handling

An exception stops normal execution.
Use `try` and `except` to handle a likely error.

### 9.1 `try` and `except`

```python
try:
    number = int(input("Enter a number: "))
    print(10 / number)
except ZeroDivisionError:
    print("The number cannot be zero.")
except ValueError:
    print("Enter a valid integer.")
```

### 9.2 `else`

The `else` block runs when no exception occurs.

```python
try:
    value = int(input("Enter a number: "))
except ValueError:
    print("Invalid input.")
else:
    print("Double:", value * 2)
```

### 9.3 `finally`

The `finally` block always runs.

```python
try:
    file = open("data.txt", "r")
except FileNotFoundError:
    print("The file does not exist.")
finally:
    print("File check complete.")
```

### 9.4 Raise an exception

```python
age = int(input("Enter age: "))

if age < 18:
    raise ValueError("Age must be 18 or greater.")

print("Registration allowed.")
```

## 10. File handling

Use `Path` for local file operations.

### 10.1 Read a file

```python
from pathlib import Path

path = Path("hello.txt")

if path.exists():
    print(path.read_text())
else:
    print("File not found.")
```

### 10.2 Write a file

```python
from pathlib import Path

Path("notes.txt").write_text("Hello, Python!")
```

Writing with `write_text()` replaces the current content.

### 10.3 Append a file

```python
from pathlib import Path

with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("\nSecond line")
```

### 10.4 Create and delete a file

```python
from pathlib import Path

path = Path("practice.txt")
path.write_text("Practice text")

print(path.exists())

path.unlink()
print(path.exists())
```

### 10.5 Read folders

```python
from pathlib import Path

for item in Path(".").iterdir():
    print(item)
```

Use `rglob("*")` to search all folders below the current folder.

```python
from pathlib import Path

for item in Path(".").rglob("*.py"):
    print(item)
```

## 11. Modules and packages

A module is a `.py` file.
A package is a folder that contains related modules.

### 11.1 Import a module

```python
import math

print(math.sqrt(16))
print(math.pi)
```

### 11.2 Import selected names

```python
from math import sqrt, pi

print(sqrt(25))
print(pi)
```

### 11.3 Built-in modules

```python
import random
from datetime import date

print(random.randint(1, 10))
print(date.today())
```

### 11.4 Third-party packages

Install a package:

```bash
python -m pip install requests
```

Import the package:

```python
import requests
```

## 12. Object-oriented programming

Object-oriented programming (OOP) joins data and actions in a class.

### 12.1 Class and object

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}. I am {self.age} years old.")

student = Student("Asha", 20)
student.introduce()
```

- `class` creates a class.
- `__init__` initializes an object.
- `self` refers to the current object.
- A method is a function inside a class.

### 12.2 Encapsulation

Encapsulation controls access to data.

```python
class Account:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance

account = Account(1000)
account.deposit(500)
print(account.get_balance())
```

The `__balance` name uses a convention to restrict direct access.

### 12.3 Inheritance

Inheritance lets a child class reuse a parent class.

```python
class Person:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"I am {self.name}.")

class Student(Person):
    def study(self):
        print(f"{self.name} studies Python.")

student = Student("Vivek")
student.speak()
student.study()
```

### 12.4 Polymorphism

Polymorphism lets different classes use the same method name.

```python
class Dog:
    def speak(self):
        print("Bark")

class Cat:
    def speak(self):
        print("Meow")

for animal in (Dog(), Cat()):
    animal.speak()
```

### 12.5 Abstraction

Abstraction hides implementation details.
Use `abc.ABC` and `@abstractmethod`.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

square = Square(5)
print(square.area())
```

### 12.6 Dunder methods

Dunder methods use names with two underscores.

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

print(Point(3, 4))
```

### 12.7 Decorator

A decorator changes a function without changing the function body.

```python
def log_call(function):
    def wrapper(*args, **kwargs):
        print("Calling:", function.__name__)
        return function(*args, **kwargs)
    return wrapper

@log_call
def greet(name):
    print("Hello,", name)

greet("Vivek")
```

## 13. NumPy

NumPy provides fast arrays and numeric operations.
Install NumPy before you use it:

```bash
python -m pip install numpy
```

### 13.1 Create arrays

```python
import numpy as np

a = np.array([1, 2, 3, 4])
b = np.zeros((2, 3))
c = np.ones((2, 3))
d = np.arange(1, 10)

print(a)
print(b)
print(c)
print(d)
```

### 13.2 Array properties

```python
array = np.array([[1, 2, 3], [4, 5, 6]])

print(array.shape)
print(array.size)
print(array.ndim)
print(array.dtype)
```

### 13.3 Index and slice

```python
array = np.array([[10, 20, 30], [40, 50, 60]])

print(array[0, 1])
print(array[:, 1])
print(array[1, :])
print(array[:1, 1:])
```

### 13.4 Operations

```python
a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a ** 2)
```

### 13.5 Broadcasting

Broadcasting applies a value to all array elements.

```python
array = np.array([[1, 2, 3], [4, 5, 6]])
print(array + 10)
```

### 13.6 Matrix operations

```python
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

print(a @ b)
print(a.T)
print(np.linalg.det(a))
```

### 13.7 Statistics

```python
numbers = np.array([10, 20, 30, 40])

print(numbers.mean())
print(numbers.sum())
print(numbers.min())
print(numbers.max())
print(numbers.std())
```

### 13.8 Deep copy

```python
source = np.array([1, 2, 3])
copy = source.copy()

copy[0] = 100

print(source)
print(copy)
```

### 13.9 Reshape and split

```python
array = np.arange(1, 13)

reshaped = array.reshape(3, 4)
print(reshaped)

parts = np.split(reshaped, 3)
print(parts)
```

## 14. Pandas

Pandas provides `Series` and `DataFrame` objects for tabular data.

```bash
python -m pip install pandas
```

### 14.1 Series

A Series is a one-column labeled data structure.

```python
import pandas as pd

scores = pd.Series([85, 92, 78], index=["Asha", "Vivek", "Ravi"])
print(scores)
print(scores["Asha"])
print(scores.mean())
```

### 14.2 DataFrame

A DataFrame is a table with rows and columns.

```python
import pandas as pd

data = {
    "Name": ["Asha", "Vivek", "Ravi"],
    "Marks": [85, 92, 78],
    "Age": [20, 21, 19]
}

df = pd.DataFrame(data)
print(df)
```

### 14.3 Read and inspect data

```python
df = pd.read_csv("Pandas/projects/heart.csv")

print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())
```

### 14.4 Select columns

```python
print(df["Age"])
print(df[["Age", "Name"]])
```

### 14.5 Select rows

```python
print(df.iloc[0])
print(df.iloc[0:3])

print(df.loc[df["Age"] > 20])
```

- `iloc` uses integer positions.
- `loc` uses labels or conditions.

### 14.6 Add and remove columns

```python
df["Passed"] = df["Marks"] >= 60
print(df)

df = df.drop(columns=["Passed"])
print(df)
```

### 14.7 Missing data

```python
print(df.isna())
print(df.isna().sum())

df_filled = df.fillna(0)
df_dropped = df.dropna()
```

Use `fillna()` only when the replacement value is correct.

### 14.8 Sort and filter

```python
print(df.sort_values("Marks", ascending=False))

passed = df[df["Marks"] >= 60]
print(passed)
```

### 14.9 Group by

```python
result = df.groupby("Age")["Marks"].mean()
print(result)
```

### 14.10 Aggregation

```python
print(df["Marks"].sum())
print(df["Marks"].mean())
print(df["Marks"].count())
print(df["Marks"].min())
print(df["Marks"].max())
```

### 14.11 Pivot table

```python
pivot = df.pivot_table(
    values="Marks",
    index="Age",
    aggfunc="mean"
)
print(pivot)
```

### 14.12 Merge

```python
left = pd.DataFrame({"id": [1, 2, 3], "name": ["Asha", "Vivek", "Ravi"]})
right = pd.DataFrame({"id": [1, 2, 4], "score": [85, 92, 75]})

inner = pd.merge(left, right, on="id", how="inner")
left_join = pd.merge(left, right, on="id", how="left")
outer_join = pd.merge(left, right, on="id", how="outer")

print(inner)
print(left_join)
print(outer_join)
```

### 14.13 Join and concat

```python
first = pd.DataFrame({"A": [1, 2]})
second = pd.DataFrame({"A": [3, 4]})

print(pd.concat([first, second], ignore_index=True))

left = pd.DataFrame({"score": [85, 92]}, index=["Asha", "Vivek"])
right = pd.DataFrame({"age": [20, 21]}, index=["Asha", "Vivek"])

print(left.join(right))
```

### 14.14 Apply functions

```python
df["Marks"] = df["Marks"].apply(lambda value: max(0, value))
print(df)
```

### 14.15 Value counts

```python
print(df["Age"].value_counts())
```

## 15. Data visualization

Matplotlib creates basic plots.
Seaborn creates statistical plots with Matplotlib.

```bash
python -m pip install matplotlib seaborn plotly
```

### 15.1 Line plot

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [10, 20, 25, 40]

plt.plot(x, y)
plt.title("Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()
```

### 15.2 Scatter plot

```python
import matplotlib.pyplot as plt

x = [20, 21, 22, 23]
y = [70, 75, 82, 88]

plt.scatter(x, y)
plt.title("Age vs Marks")
plt.xlabel("Age")
plt.ylabel("Marks")
plt.show()
```

### 15.3 Bar chart

```python
import matplotlib.pyplot as plt

names = ["Asha", "Vivek", "Ravi"]
marks = [85, 92, 78]

plt.bar(names, marks)
plt.title("Student Marks")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.show()
```

### 15.4 Histogram

```python
import matplotlib.pyplot as plt

marks = [45, 55, 60, 72, 75, 80, 85, 90, 95]

plt.hist(marks, bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Students")
plt.show()
```

### 15.5 Heatmap

```python
import seaborn as sns
import matplotlib.pyplot as plt

data = [[1, 0.8], [0.8, 1]]
sns.heatmap(data, annot=True)
plt.show()
```

### 15.6 Seaborn boxplot

```python
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "course": ["Python", "Python", "SQL", "SQL"],
    "score": [85, 92, 78, 88]
}

sns.boxplot(data=data, x="course", y="score")
plt.show()
```

## 16. Practice tasks

Complete these tasks in your local machine.
Create one Python file for each task.

### Task 1: Personal profile

Write a program that:

1. Reads a name, age, and height.
2. Stores the values in variables.
3. Prints a profile card.

Solution:

```python
name = input("Enter name: ")
age = int(input("Enter age: "))
height = float(input("Enter height: "))

print("=" * 30)
print("PROFILE")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Height: {height}")
print("=" * 30)
```

### Task 2: Calculator

Write a calculator that uses `+`, `-`, `*`, `/`, `//`, and `%`.

Solution:

```python
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /, //, %): ")

if operation == "+":
    result = a + b
elif operation == "-":
    result = a - b
elif operation == "*":
    result = a * b
elif operation == "/":
    if b == 0:
        print("Division by zero is not allowed.")
        result = None
    else:
        result = a / b
elif operation == "//":
    if b == 0:
        print("Division by zero is not allowed.")
        result = None
    else:
        result = a // b
elif operation == "%":
    if b == 0:
        print("Division by zero is not allowed.")
        result = None
    else:
        result = a % b
else:
    print("Invalid operation.")
    result = None

if result is not None:
    print("Result:", result)
```

### Task 3: Number analysis

Write a program that reads a number.
Print whether the number is positive, negative, or zero.
Print whether the number is even or odd.

Solution:

```python
number = int(input("Enter a number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

### Task 4: Multiplication table

Write a program that prints the table of a number from 1 to 10.

Solution:

```python
number = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")
```

### Task 5: Sum and average

Read five numbers.
Print their sum and average.

Solution:

```python
numbers = []

for i in range(5):
    value = float(input(f"Enter number {i + 1}: "))
    numbers.append(value)

total = sum(numbers)
average = total / len(numbers)

print("Numbers:", numbers)
print("Sum:", total)
print("Average:", average)
```

### Task 6: Second largest value

Find the second largest value in a list.
Do not use `sort()`.

Solution:

```python
numbers = [12, 52, 11, 45, 67, 89]

largest = numbers[0]
second_largest = numbers[0]

for number in numbers:
    if number > largest:
        second_largest = largest
        largest = number
    elif number > second_largest:
        second_largest = number

print("Largest:", largest)
print("Second largest:", second_largest)
```

### Task 7: Student dictionary

Create a dictionary of student names and marks.
Print the student with the highest marks.

Solution:

```python
students = {
    "Asha": 92,
    "Vivek": 88,
    "Ravi": 95
}

top_name = max(students, key=students.get)

print("Top student:", top_name)
print("Marks:", students[top_name])
```

### Task 8: Safe division

Read two numbers.
Divide the first number by the second number.
Handle invalid input and division by zero.

Solution:

```python
try:
    a = float(input("Enter dividend: "))
    b = float(input("Enter divisor: "))
    print("Result:", a / b)
except ZeroDivisionError:
    print("Division by zero is not allowed.")
except ValueError:
    print("Enter valid numbers.")
```

### Task 9: Notes file manager

Create a program that can:

1. Write text to `notes.txt`.
2. Read `notes.txt`.
3. Append text to `notes.txt`.

Solution:

```python
from pathlib import Path

path = Path("notes.txt")

print("1. Write")
print("2. Read")
print("3. Append")

choice = input("Enter choice: ")

if choice == "1":
    text = input("Enter text: ")
    path.write_text(text, encoding="utf-8")
    print("Text written.")
elif choice == "2":
    if path.exists():
        print(path.read_text(encoding="utf-8"))
    else:
        print("File does not exist.")
elif choice == "3":
    text = input("Enter text to append: ")
    with path.open("a", encoding="utf-8") as file:
        file.write("\n" + text)
    print("Text appended.")
else:
    print("Invalid choice.")
```

### Task 10: NumPy operations

Create two 2x3 arrays.
Print addition, multiplication, mean, and transpose.

Solution:

```python
import numpy as np

a = np.array([[1, 2, 3], [4, 5, 6]])
b = np.array([[6, 5, 4], [3, 2, 1]])

print("Addition:")
print(a + b)

print("Multiplication:")
print(a * b)

print("Mean:", a.mean())
print("Transpose:")
print(a.T)
```

### Task 11: Pandas CSV analysis

Read `Pandas/projects/heart.csv`.
Print:

1. The first five rows.
2. The number of rows and columns.
3. Missing values in each column.
4. The first numeric column mean.

Solution:

```python
import pandas as pd

df = pd.read_csv("Pandas/projects/heart.csv")

print(df.head())
print("Shape:", df.shape)
print("Missing values:")
print(df.isna().sum())

numeric_columns = df.select_dtypes(include="number").columns
if len(numeric_columns) > 0:
    column = numeric_columns[0]
    print(f"Mean of {column}:")
    print(df[column].mean())
```

### Task 12: Simple chart

Read this data and create a bar chart:

```python
names = ["Asha", "Vivek", "Ravi"]
marks = [85, 92, 78]
```

Solution:

```python
import matplotlib.pyplot as plt

names = ["Asha", "Vivek", "Ravi"]
marks = [85, 92, 78]

plt.bar(names, marks)
plt.title("Student Marks")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.show()
```

## 17. Homework set

Complete all homework before the projects.

### Homework 1

Write a program that reads a year.
Print whether the year is a leap year.

Solution:

```python
year = int(input("Enter year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")
```

### Homework 2

Write a function that returns the sum of a list.

Solution:

```python
def get_sum(values):
    total = 0
    for value in values:
        total += value
    return total

print(get_sum([10, 20, 30]))
```

### Homework 3

Create a tuple of five integers.
Print the minimum and maximum values.

Solution:

```python
numbers = (10, 45, 23, 67, 12)

print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
```

### Homework 4

Create a set of at least eight numbers.
Remove the duplicates.
Print the unique values in ascending order.

Solution:

```python
numbers = [1, 2, 2, 3, 4, 4, 5, 5]
unique_numbers = set(numbers)

print(sorted(unique_numbers))
```

### Homework 5

Create a `Student` class.
The class must store name and marks.
Add a method that returns the grade.

Grade rule:

- 90 or greater: A
- 75 or greater: B
- 60 or greater: C
- Below 60: Fail

Solution:

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_grade(self):
        if self.marks >= 90:
            return "A"
        if self.marks >= 75:
            return "B"
        if self.marks >= 60:
            return "C"
        return "Fail"

student = Student("Asha", 92)
print(student.name, student.get_grade())
```

### Homework 6

Create a CSV file named `students.csv` with columns `name`, `age`, and `marks`.
Use Pandas to read the file.
Print students who scored 75 or more.

Solution:

```python
from pathlib import Path
import pandas as pd

path = Path("students.csv")

path.write_text(
    "name,age,marks\n"
    "Asha,20,92\n"
    "Vivek,21,88\n"
    "Ravi,19,65\n",
    encoding="utf-8"
)

df = pd.read_csv(path)
result = df[df["marks"] >= 75]

print(result)
```

## 18. Project 1: Console bank system

This project is similar to `OOPsPython/projects.py`.

### 18.1 Requirements

Create a Python console program that:

1. Creates a bank account.
2. Deposits money.
3. Withdraws money.
4. Shows account details.
5. Updates account details.
6. Deletes an account.
7. Saves all accounts in `bank.json`.
8. Handles invalid input.

### 18.2 Suggested account format

```json
{
    "account_number": 1001,
    "name": "Asha",
    "pin": "1234",
    "balance": 500.0
}
```

### 18.3 Solution

Save this code as `bank_project.py`.

```python
import json
from pathlib import Path

DATABASE = Path("bank.json")


def load_accounts():
    if not DATABASE.exists():
        return []

    try:
        with DATABASE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_accounts(accounts):
    with DATABASE.open("w", encoding="utf-8") as file:
        json.dump(accounts, file, indent=4)


def find_account(accounts, account_number, pin):
    for account in accounts:
        if (
            account["account_number"] == account_number
            and account["pin"] == pin
        ):
            return account
    return None


def create_account(accounts):
    name = input("Enter name: ").strip()
    pin = input("Enter 4-digit PIN: ").strip()

    if len(pin) != 4 or not pin.isdigit():
        print("PIN must contain four digits.")
        return

    account_numbers = [
        account["account_number"] for account in accounts
    ]
    account_number = max(account_numbers, default=1000) + 1

    account = {
        "account_number": account_number,
        "name": name,
        "pin": pin,
        "balance": 0.0
    }

    accounts.append(account)
    save_accounts(accounts)

    print("Account created.")
    print("Account number:", account_number)


def deposit(accounts):
    try:
        account_number = int(input("Enter account number: "))
        pin = input("Enter PIN: ").strip()
        amount = float(input("Enter deposit amount: "))
    except ValueError:
        print("Invalid input.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    account = find_account(accounts, account_number, pin)
    if account is None:
        print("Account or PIN is invalid.")
        return

    account["balance"] += amount
    save_accounts(accounts)
    print("Balance:", account["balance"])


def withdraw(accounts):
    try:
        account_number = int(input("Enter account number: "))
        pin = input("Enter PIN: ").strip()
        amount = float(input("Enter withdraw amount: "))
    except ValueError:
        print("Invalid input.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    account = find_account(accounts, account_number, pin)
    if account is None:
        print("Account or PIN is invalid.")
        return

    if amount > account["balance"]:
        print("Insufficient balance.")
        return

    account["balance"] -= amount
    save_accounts(accounts)
    print("Balance:", account["balance"])


def view_account(accounts):
    try:
        account_number = int(input("Enter account number: "))
    except ValueError:
        print("Invalid account number.")
        return

    pin = input("Enter PIN: ").strip()
    account = find_account(accounts, account_number, pin)

    if account is None:
        print("Account or PIN is invalid.")
        return

    print("Account number:", account["account_number"])
    print("Name:", account["name"])
    print("Balance:", account["balance"])


def main():
    accounts = load_accounts()

    while True:
        print("\nBank Menu")
        print("1. Create account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. View account")
        print("5. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            create_account(accounts)
        elif choice == "2":
            deposit(accounts)
        elif choice == "3":
            withdraw(accounts)
        elif choice == "4":
            view_account(accounts)
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
```

Run the project:

```bash
python bank_project.py
```

### 18.4 Extension tasks

1. Add account deletion.
2. Add account details update.
3. Add a transaction log.
4. Add unit tests for `find_account()`.

## 19. Project 2: CSV sales analysis

This project uses Pandas and Matplotlib.

### 19.1 Requirements

Create `sales.csv` with these columns:

- `product`
- `quantity`
- `price`

Create a Python program that:

1. Reads `sales.csv`.
2. Calculates `total = quantity * price`.
3. Finds total sales for each product.
4. Finds the highest-selling product.
5. Displays a bar chart.
6. Saves `sales_report.csv`.

### 19.2 Solution

Save this code as `sales_analysis.py`.

```python
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

path = Path("sales.csv")

if not path.exists():
    path.write_text(
        "product,quantity,price\n"
        "Laptop,3,60000\n"
        "Mouse,10,500\n"
        "Keyboard,5,1500\n"
        "Laptop,2,60000\n"
        "Mouse,8,500\n",
        encoding="utf-8"
    )

df = pd.read_csv(path)

df["total"] = df["quantity"] * df["price"]

product_sales = df.groupby("product")["total"].sum()

print("Sales data:")
print(df)

print("\nProduct total:")
print(product_sales)

highest_product = product_sales.idxmax()
highest_value = product_sales.max()

print(f"\nHighest sales: {highest_product} - {highest_value}")

df.to_csv("sales_report.csv", index=False)

product_sales.plot(kind="bar")
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()
```

Run the project:

```bash
python sales_analysis.py
```

Open `sales_report.csv` after the program runs.

### 19.3 Extension tasks

1. Add a missing-value check.
2. Calculate the average sale amount.
3. Add a pie chart.
4. Read a CSV from a folder selected by the user.

## 20. Data project review

Use the repository datasets for more practice:

- `Pandas/projects/heart.csv`
- `Pandas/projects/IMDB-Movie-Data.csv`
- `Pandas/projects/amazon.csv`
- `Pandas/projects/udemy_courses.csv`
- `Pandas/projects/anime.csv`
- `Pandas/projects/counties.ipynb`
- `Pandas/projects/amazon.ipynb`
- `Pandas/projects/heart.ipynb`
- `Pandas/projects/movie.ipynb`
- `Pandas/projects/udemy.ipynb`
- `DataVisualization/project/IPL.csv`
- `DataVisualization/project/ipl_project.ipynb`

Suggested analysis sequence:

1. Load the CSV.
2. Inspect the shape and columns.
3. Show the first five rows.
4. Check data types.
5. Count missing values.
6. Remove or fill missing values.
7. Select relevant columns.
8. Apply a filter.
9. Group or aggregate the data.
10. Create a chart.
11. Write the result to a new CSV.

## 21. Final revision checklist

Confirm that you can do all of these actions:

- Print text and variables.
- Read input and convert its type.
- Use arithmetic, comparison, and logical operators.
- Use `if`, `elif`, `else`, `for`, and `while`.
- Create and call functions.
- Use `*args` and `**kwargs`.
- Use lists, tuples, sets, and dictionaries.
- Handle exceptions with `try`, `except`, `else`, and `finally`.
- Read, write, append, and delete files.
- Create classes and objects.
- Use inheritance, encapsulation, polymorphism, and abstraction.
- Create and index NumPy arrays.
- Reshape NumPy arrays and use broadcasting.
- Create and filter Pandas DataFrames.
- Merge, join, concatenate, and group Pandas data.
- Create line, scatter, bar, histogram, and heatmap plots.
- Complete both projects without copying from memory.
