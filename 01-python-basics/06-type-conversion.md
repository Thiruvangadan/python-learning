## 1. What Is Type Conversion?

Type conversion means converting a value from one data type to another.

Python supports two main types of conversion:

1. Implicit type conversion
2. Explicit type conversion (type casting)

## 2. Implicit Type Conversion

Implicit conversion happens automatically when Python converts a value from one type to another during an operation.

Example:

```python
a = 10       # int
b = 2.5      # float

result = a + b

print(result)
print(type(result))
```

Output:

```text
12.5
<class 'float'>
```

Python automatically converts the integer to a float for the calculation.

This is also called type promotion in this context.

Another example:

```python
a = 5
b = 2

result = a / b

print(result)
print(type(result))
```

Output:

```text
2.5
<class 'float'>
```

In Python, `/` performs true division and returns a float.

## 3. Explicit Type Conversion

Explicit conversion happens when the programmer manually converts a value into another type.

Python provides several built-in conversion functions.

| Function | Converts to |
|---|---|
| `int()` | Integer |
| `float()` | Float |
| `str()` | String |
| `bool()` | Boolean |
| `complex()` | Complex number |
| `list()` | List |
| `tuple()` | Tuple |
| `set()` | Set |
| `dict()` | Dictionary (from suitable key-value data) |

### A. int() — Convert to Integer

```python
x = 10.8
y = int(x)

print(y)
print(type(y))
```

Output:

```text
10
<class 'int'>
```

**Important:** `int()` truncates the decimal part towards zero. It does not round the number.

```python
print(int(10.9))   # 10
print(int(-10.9))  # -10
```

Converting a numeric string:

```python
age = "23"

converted_age = int(age)

print(converted_age)
print(type(converted_age))
```

Output:

```text
23
<class 'int'>
```

Invalid conversion:

```python
# int("23.5")  # ValueError
```

### B. float() — Convert to Float

```python
x = 10
y = float(x)

print(y)
print(type(y))
```

Output:

```text
10.0
<class 'float'>
```

Converting a numeric string:

```python
price = "99.50"

converted_price = float(price)

print(converted_price)
```

Output:

```text
99.5
```

### C. str() — Convert to String

```python
age = 23

message = "My age is " + str(age)

print(message)
```

Output:

```text
My age is 23
```

Without `str(age)`, Python raises a `TypeError` because it cannot directly concatenate a string and an integer.

### D. bool() — Convert to Boolean

Python converts values into either `True` or `False`.

```python
print(bool(1))
print(bool(0))
print(bool(""))
print(bool("Hello"))
print(bool([]))
print(bool([1, 2]))
```

Output:

```text
True
False
False
True
False
True
```

General rules:

- Zero, `None` and empty collections are false-like.
- Most other objects are true-like.

**Important:** A non-empty string is truthy, even if its content is `"False"`.

```python
print(bool("False"))  # True
```

This happens because the string is not empty. Python does not interpret its text as a Boolean value.

### E. complex() — Convert to Complex

```python
x = 10

y = complex(x)

print(y)
print(type(y))
```

Output:

```text
(10+0j)
<class 'complex'>
```

It can also accept real and imaginary parts:

```python
number = complex(2, 3)

print(number)
```

Output:

```text
(2+3j)
```

## 4. Converting Between Collection Types

Python allows conversion between lists, tuples and sets.

### A. list()

Converts an iterable into a list.

```python
numbers = (10, 20, 30)

result = list(numbers)

print(result)
print(type(result))
```

Output:

```text
[10, 20, 30]
<class 'list'>
```

### B. tuple()

Converts an iterable into a tuple.

```python
numbers = [10, 20, 30]

result = tuple(numbers)

print(result)
print(type(result))
```

Output:

```text
(10, 20, 30)
<class 'tuple'>
```

### C. set()

Converts an iterable into a set.

```python
numbers = [10, 20, 20, 30, 30]

result = set(numbers)

print(result)
print(type(result))
```

Output (order may vary):

```text
{10, 20, 30}
<class 'set'>
```

Duplicate values are removed.

### D. dict()

Creates a dictionary from suitable key-value pairs.

```python
student_data = [
    ("name", "Ash"),
    ("age", 23),
    ("city", "Kochi")
]

student = dict(student_data)

print(student)
```

Output:

```text
{'name': 'Ash', 'age': 23, 'city': 'Kochi'}
```

Each pair provides one key and its corresponding value.

## 5. Type Conversion Errors

Not every value can be converted into every data type.

Example:

```python
age = "twenty"

converted_age = int(age)
```

This produces a `ValueError` because `"twenty"` is not a valid numeric representation.

Common errors:

| Error | Example | Reason |
|---|---|---|
| `ValueError` | `int("hello")` | Value has an unsuitable format |
| `TypeError` | `int(None)` | Unsupported input type |
| `TypeError` | `"Age: " + 23` | Cannot concatenate a string and integer directly |

### Practical Example

```python
age = input("Enter your age: ")

if age.isdigit():
    age = int(age)
    print("Next year you will be:", age + 1)
else:
    print("Please enter a valid positive whole number.")
```

`isdigit()` is a simple check for digit characters. It does not accept negative numbers or decimal values, so it is not a universal number validator.

## 6. Implicit vs Explicit Conversion

| Feature | Implicit | Explicit |
|---|---|---|
| Who performs it? | Python | Programmer |
| Automatic? | Yes | No |
| Example | `10 + 2.5` | `int("10")` |
| Purpose | Make compatible operations possible | Control the data type |

## 7. Real-World Example — User Input

```python
name = input("Enter your name: ")
age = input("Enter your age: ")

age = int(age)

print("Hello", name)
print("Your age is", age)
print("Next year you will be", age + 1)
```

Example interaction:

```text
Enter your name: Ash
Enter your age: 23
Hello Ash
Your age is 23
Next year you will be 24
```

Notice that `input()` returns a string, even when the user enters a number. We explicitly convert the age using `int()`.

## 8. Practice Tasks

- [ ] Convert an integer into a float.
- [ ] Convert a float into an integer and observe truncation.
- [ ] Convert a numeric string into an integer.
- [ ] Convert an integer into a string and concatenate it with text.
- [ ] Experiment with `bool()` using zero, non-zero numbers, empty strings and non-empty strings.
- [ ] Convert a list into a tuple.
- [ ] Convert a list containing duplicates into a set.
- [ ] Create a dictionary using a list of key-value pairs.
- [ ] Experiment with invalid conversions and observe the errors.
- [ ] Write a program that accepts a user's age and calculates their age next year.

---

**Next Topic:** Input and Output in Python
