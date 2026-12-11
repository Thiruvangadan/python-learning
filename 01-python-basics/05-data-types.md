# Python Data Types

## 1. What Are Data Types?

A data type tells Python what kind of object a value represents.

Different data types support different operations.

Example:

```python
name = "Ash"
age = 23
height = 172.5
is_student = True

print(type(name))
print(type(age))
print(type(height))
print(type(is_student))
```

Output:

```text
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

## 2. Built-in Python Data Types

Python provides several built-in data types.

| Category | Data Types |
|---|---|
| Numeric | `int`, `float`, `complex` |
| Text | `str` |
| Boolean | `bool` |
| Sequence | `list`, `tuple`, `range` |
| Mapping | `dict` |
| Set | `set`, `frozenset` |
| Binary | `bytes`, `bytearray`, `memoryview` |
| None | `NoneType` |

## 3. Numeric Data Types

### Integer (`int`)

An integer represents a whole number without a decimal point.

```python
age = 23
temperature = -5
count = 0

print(type(age))
```

Output:

```text
<class 'int'>
```

Python integers can grow beyond the range of fixed-size 32-bit or 64-bit integers, subject to available memory.

### Float (`float`)

A float represents a floating-point number.

```python
price = 99.99
height = 172.5
temperature = -2.5

print(type(price))
```

Output:

```text
<class 'float'>
```

Floating-point numbers may have precision limitations.

```python
print(0.1 + 0.2)
```

Output:

```text
0.30000000000000004
```

This happens because many decimal fractions cannot be represented exactly in binary floating-point.

For financial calculations, Python's `decimal` module may be more appropriate.

### Complex (`complex`)

Complex numbers contain a real part and an imaginary part.

Python uses `j` for the imaginary part.

```python
number = 2 + 3j

print(number)
print(type(number))
print(number.real)
print(number.imag)
```

Output:

```text
(2+3j)
<class 'complex'>
2.0
3.0
```

Complex numbers are useful in mathematics, engineering and scientific computing.

## 4. String (`str`)

A string represents text.

Strings can be created using single, double or triple quotes.

```python
name = 'Ash'
city = "Kochi"

message = """Welcome
to Python
programming!"""

print(name)
print(city)
print(message)
```

Strings are immutable, meaning their contents cannot be modified in place after creation.

```python
name = "Python"

# This raises a TypeError:
# name[0] = "J"
```

## 5. Boolean (`bool`)

A Boolean represents one of two values:

- `True`
- `False`

```python
is_logged_in = True
is_admin = False

print(type(is_logged_in))
```

Output:

```text
<class 'bool'>
```

Booleans are commonly used in conditions.

```python
age = 20

is_adult = age >= 18

print(is_adult)
```

Output:

```text
True
```

## 6. NoneType (`None`)

`None` represents the absence of a value.

It is different from `0`, `False` and an empty string.

```python
result = None

print(result)
print(type(result))
```

Output:

```text
None
<class 'NoneType'>
```

Use `is None` to check whether a value is `None`.

```python
user_name = None

if user_name is None:
    print("Username is not assigned yet")
```

## 7. Sequence Data Types

### List (`list`)

A list stores multiple values in a single variable.

```python
fruits = ["apple", "banana", "orange"]

print(fruits)
print(type(fruits))
```

Lists are:

- Ordered
- Mutable
- Allow duplicate values
- Can contain different data types

Example:

```python
fruits = ["apple", "banana", "orange"]

fruits.append("mango")

print(fruits)
```

Output:

```text
['apple', 'banana', 'orange', 'mango']
```

### Tuple (`tuple`)

A tuple is similar to a list, but it is immutable.

```python
coordinates = (10, 20, 30)

print(coordinates)
print(type(coordinates))
```

Tuples are:

- Ordered
- Immutable
- Allow duplicate values
- Can contain different data types

Example:

```python
coordinates = (10, 20, 30)

# This raises a TypeError:
# coordinates[0] = 100
```

### Range (`range`)

A range represents a sequence of integers, commonly used in loops.

```python
numbers = range(1, 6)

print(numbers)
print(list(numbers))
```

Output:

```text
range(1, 6)
[1, 2, 3, 4, 5]
```

The ending value is excluded.

Syntax:

```python
range(start, stop, step)
```

Example:

```python
for number in range(1, 6):
    print(number)
```

Output:

```text
1
2
3
4
5
```

## 8. Dictionary (`dict`)

A dictionary stores data in key-value pairs.

```python
student = {
    "name": "Ash",
    "age": 23,
    "city": "Kochi"
}

print(student)
print(type(student))
```

We can access values using their keys.

```python
print(student["name"])
print(student["age"])
```

Output:

```text
Ash
23
```

Dictionaries are:

- Insertion-ordered (guaranteed by Python 3.7+).
- Mutable.
- Based on unique keys.
- Able to store different value types.

Example:

```python
student["age"] = 24
student["course"] = "Python"

print(student)
```

## 9. Set (`set`)

A set stores unique elements.

```python
numbers = {1, 2, 3, 4, 4, 5}

print(numbers)
print(type(numbers))
```

Output (order may vary):

```text
{1, 2, 3, 4, 5}
<class 'set'>
```

Sets are:

- Unordered.
- Mutable.
- Do not allow duplicate elements.
- Useful for membership testing and set operations.

Example:

```python
numbers = {1, 2, 3}

numbers.add(4)

print(numbers)
```

An empty set must be created using `set()`.

```python
empty_set = set()
empty_dict = {}

print(type(empty_set))
print(type(empty_dict))
```

Output:

```text
<class 'set'>
<class 'dict'>
```

`{}` creates an empty dictionary, not an empty set.

## 10. Binary Data Types

Python provides data types for handling binary data.

| Type | Description |
|---|---|
| `bytes` | Immutable sequence of bytes |
| `bytearray` | Mutable sequence of bytes |
| `memoryview` | Provides access to binary data without copying it |

Example:

```python
data = b"Hello"

print(data)
print(type(data))
```

Output:

```text
b'Hello'
<class 'bytes'>
```

A bytearray can be modified.

```python
data = bytearray(b"Hello")

data[0] = 74

print(data)
```

Output:

```text
bytearray(b'Jello')
```

These types are useful for working with files, images and network communication.

## 11. Mutable vs Immutable

Mutable objects can be modified after creation.

Immutable objects cannot be modified in place after creation.

| Mutable | Immutable |
|---|---|
| `list` | `int` |
| `dict` | `float` |
| `set` | `bool` |
| `bytearray` | `str` |
| | `tuple` |
| | `bytes` |
| | `frozenset` |
| | `complex` |
| | `NoneType` |
| | `range` |

**Important:** A tuple itself is immutable, but it can contain a mutable object, such as a list, whose contents can still change.

Example:

```python
numbers = [10, 20, 30]

numbers[0] = 100

print(numbers)
```

Output:

```text
[100, 20, 30]
```

But strings cannot be modified in place.

```python
name = "Python"

# This raises a TypeError:
# name[0] = "J"
```

## 12. Checking Data Types

### `type()`

Returns the type of an object.

```python
age = 23

print(type(age))
```

Output:

```text
<class 'int'>
```

### `isinstance()`

Checks whether an object belongs to a particular type or its subclass.

```python
age = 23

print(isinstance(age, int))
print(isinstance(age, str))
```

Output:

```text
True
False
```

We can also check multiple types.

```python
value = 10

print(isinstance(value, (int, float)))
```

Output:

```text
True
```

Use `type()` to inspect an exact type and `isinstance()` to check type membership, including subclasses.

## 13. Quick Comparison

| Data Type | Ordered? | Mutable? | Duplicates? |
|---|---|---|---|
| `list` | Yes | Yes | Yes |
| `tuple` | Yes | No | Yes |
| `set` | No | Yes | No |
| `dict` | Yes | Yes | Keys: No |
| `str` | Yes | No | Yes |
| `range` | Yes | No | No |

## 14. Practice Tasks

- [ ] Create variables using `int`, `float` and `complex`.
- [ ] Check their types using `type()`.
- [ ] Create a string using single, double and triple quotes.
- [ ] Create a Boolean variable and use it in a condition.
- [ ] Create a variable with `None` and check it using `is None`.
- [ ] Create a list and modify one of its elements.
- [ ] Create a tuple and try modifying an element.
- [ ] Create a dictionary containing student information.
- [ ] Create a set containing duplicate values and observe the result.
- [ ] Experiment with `type()` and `isinstance()`.

---
