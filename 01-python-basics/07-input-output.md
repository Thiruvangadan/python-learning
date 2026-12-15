## 1. Introduction

Input and output allow Python programs to communicate with users.

- **Input:** Receiving information from the user.
- **Output:** Displaying information to the user.

Python provides two commonly used built-in functions:

- `input()` — receives user input.
- `print()` — displays output.

## 2. Output Using `print()`

The `print()` function displays information in the terminal.

```python
print("Hello, World!")
print(100)
print(10 + 20)
```

Output:

```text
Hello, World!
100
30
```

We can display multiple values in one statement:

```python
name = "Ash"
age = 23

print(name, age)
```

Output:

```text
Ash 23
```

### The `sep` Parameter

The `sep` parameter controls the separator between multiple values.

```python
print("Python", "Java", "JavaScript")
```

Output:

```text
Python Java JavaScript
```

Custom separator:

```python
print("Python", "Java", "JavaScript", sep=" | ")
```

Output:

```text
Python | Java | JavaScript
```

### The `end` Parameter

By default, `print()` ends with a newline character (`\n`).

```python
print("Hello")
print("World")
```

Output:

```text
Hello
World
```

We can change the ending:

```python
print("Hello", end=" ")
print("World")
```

Output:

```text
Hello World
```

**Remember:**
- `sep` controls the separator between values.
- `end` controls what gets printed after the statement.

## 3. Escape Sequences

Escape sequences represent special characters inside strings.

| Sequence | Meaning |
|---|---|
| `\n` | New line |
| `\t` | Horizontal tab |
| `\\` | Backslash |
| `\"` | Double quotation mark |
| `\'` | Single quotation mark |

Examples:

```python
print("Hello\nWorld")
print("Name:\tAsh")
print("Python is \"easy to learn\".")
```

## 4. Input Using `input()`

The `input()` function receives information from the user.

```python
name = input("Enter your name: ")

print("Hello", name)
```

**Important:** The `input()` function always returns a string, regardless of what the user enters.

Example:

```python
age = input("Enter your age: ")

print(type(age))
```

Entering `23` still produces:

```text
<class 'str'>
```

## 5. Converting User Input

Since `input()` returns a string, we need type conversion when performing numerical calculations.

Incorrect:

```python
num1 = input("Enter first number: ")
num2 = input("Enter second number: ")

print(num1 + num2)
```

Entering `10` and `20` produces `1020` because Python concatenates the strings.

Correct:

```python
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print(num1 + num2)
```

For decimal input:

```python
price = float(input("Enter product price: "))
print(price)
```

## 6. Formatted Output Using f-Strings

F-strings make it easier to include variables and expressions inside strings.

```python
name = "Ash"
age = 23

print(f"My name is {name} and I am {age} years old.")
```

Expressions can also be evaluated inside curly braces:

```python
a = 10
b = 20

print(f"The sum is {a + b}")
```

### Decimal Formatting

```python
price = 99.98765

print(f"Price: {price:.2f}")
```

Output:

```text
Price: 99.99
```

- `.2f` displays two decimal places.
- `.3f` displays three decimal places.

## 7. Practical Example

```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in meters: "))

print("\n----- User Information -----")

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Height: {height:.2f} meters")

print(f"Next year, you will be {age + 1} years old.")
```

This example combines input, type conversion, output, escape sequences and f-strings.

## 8. Common Mistakes

| Mistake | Explanation |
|---|---|
| Forgetting `int()` | Numerical input remains a string. |
| Using `+` with strings | It concatenates strings instead of adding numbers. |
| Using `int()` for decimal strings | `int("12.5")` raises a `ValueError`. |
| Forgetting quotation marks | Python may interpret text as a variable name. |
| Confusing `sep` and `end` | They control different parts of printed output. |

## 9. Practice Exercises

1. Ask for the user's first name and last name. Display their full name.
2. Ask for two numbers and display their sum, difference, product and division.
3. Convert Celsius to Fahrenheit using `F = (C * 9/5) + 32`.
4. Ask for a product name and price. Display the price with two decimal places.
5. Ask for a birth year and calculate the user's approximate age.

## 10. Interview Questions

**Q1. What is the purpose of `print()`?**

It displays information in the terminal.

**Q2. What does `input()` return?**

It always returns a string.

**Q3. What is the difference between `sep` and `end`?**

`sep` separates multiple values, while `end` controls what is printed at the end of a `print()` statement.

**Q4. What are f-strings?**

Formatted string literals that allow variables and expressions to be embedded inside strings using curly braces.

**Q5. Why do we use `int(input())`?**

Because `input()` returns a string, and `int()` converts valid numerical input into an integer.

---

## Chapter Summary

In this chapter, we learned:

- Displaying output using `print()`.
- Using `sep` and `end`.
- Escape sequences.
- Receiving input using `input()`.
- Converting user input into numerical types.
- Formatting output using f-strings.
