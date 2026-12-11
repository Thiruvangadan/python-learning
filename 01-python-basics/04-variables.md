# Variables in Python

## 1. What Is a Variable?

A variable is a name that refers to an object in memory.

It allows us to store and work with information in a program.

```python
name = "Ash"
age = 23
height = 172.5

print(name)
print(age)
print(height)
```

Output:

```text
Ash
23
172.5
```

Here:
- `name` refers to the string `"Ash"`.
- `age` refers to the integer `23`.
- `height` refers to the float `172.5`.

**Important:** Python variables are names bound to objects, not fixed boxes that permanently contain values.

## 2. Creating Variables

We create a variable using the assignment operator `=`.

```python
city = "Kochi"
```

| Part | Meaning |
|---|---|
| `city` | Variable name |
| `=` | Assignment operator |
| `"Kochi"` | Assigned value |

Python does not require us to declare a variable's type before assigning a value.

For example:

```python
age = 23
```

We don't need to declare `age` as an integer beforehand.

## 3. Dynamic Typing

Python is a dynamically typed language.

A variable name can refer to objects of different types during program execution.

```python
value = 100
print(value)

value = "Hello"
print(value)

value = 10.5
print(value)
```

Output:

```text
100
Hello
10.5
```

Python determines the type of an object at runtime.

We can inspect an object's type using `type()`.

```python
value = 100
print(type(value))

value = "Hello"
print(type(value))
```

Output:

```text
<class 'int'>
<class 'str'>
```

Dynamic typing does not mean Python ignores data types. Types are associated with objects and checked at runtime.

## 4. Multiple Variable Assignment

Python supports different ways of assigning values.

### Single Assignment

```python
name = "Ash"
age = 23
```

### Multiple Assignment

We can assign different values to multiple variables in one statement.

```python
name, age, city = "Ash", 23, "Kochi"

print(name)
print(age)
print(city)
```

Output:

```text
Ash
23
Kochi
```

### Assigning the Same Value

```python
a = b = c = 100

print(a, b, c)
```

Output:

```text
100 100 100
```

All three names refer to the same object at the time of assignment.

## 5. Reassigning Variables

We can assign a new value to an existing variable.

```python
score = 50
print(score)

score = 90
print(score)
```

Output:

```text
50
90
```

The name `score` now refers to the integer object `90`.

## 6. Variable Naming Rules

Python has rules for naming variables.

### Valid Names

```python
name = "Ash"
user_age = 23
_marks = 95
total2 = 500
```

### Invalid Names

```python
# 2name = "Ash"       # Cannot start with a number
# user-name = "Ash"   # Hyphens are not allowed
# user name = "Ash"   # Spaces are not allowed
# class = "Python"    # Reserved keyword
```

### Naming Conventions

Python commonly uses `snake_case` for variable names.

```python
user_name = "Ash"
total_price = 500
student_marks = 95
```

Use meaningful variable names to make code easier to understand.

```python
# Less readable
x = 500
y = 20

# More readable
product_price = 500
quantity = 20
```

## 7. Constants in Python

A constant is a value that is intended to remain unchanged during program execution.

Python does not enforce constants using a special declaration keyword.

Instead, uppercase names are used as a convention.

```python
PI = 3.14159
MAX_USERS = 100
APP_NAME = "My Application"
```

These variables can technically be reassigned, but developers generally avoid changing them.

## 8. Object Identity and id()

Python provides the built-in `id()` function to retrieve an object's identity.

```python
a = 100
b = 100

print(id(a))
print(id(b))
```

Python implementations may reuse immutable objects, including some small integers.

Do not rely on object identity to compare values. Use `==` to compare values.

```python
a = 100
b = 100

print(a == b)  # True
```

We will explore object identity and memory behaviour in the advanced Python chapters.

## 9. Swapping Variables

Python allows us to swap two variables without using a temporary variable.

```python
a = 10
b = 20

a, b = b, a

print(a)
print(b)
```

Output:

```text
20
10
```

This is achieved using multiple assignment, also known as tuple unpacking.

## 10. Common Mistakes

| Mistake | Explanation |
|---|---|
| Using `=` instead of `==` in a comparison | `=` assigns; `==` compares |
| Starting a variable name with a number | Not allowed |
| Using Python keywords as variable names | Reserved words cannot be used |
| Using unclear names | Makes code harder to understand |
| Assuming a variable has a permanent type | Python supports dynamic typing |

## 11. Practice Tasks

- [ ] Create variables to store your name, age and city.
- [ ] Display the type of each variable using `type()`.
- [ ] Assign different data types to the same variable.
- [ ] Assign values to three variables in one statement.
- [ ] Assign the same value to three different variables.
- [ ] Swap two variables without using a temporary variable.
- [ ] Create three constants using uppercase naming conventions.
- [ ] Experiment with `id()` and compare it with `==`.

---
