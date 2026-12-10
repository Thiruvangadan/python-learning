# Python Syntax and Indentation

## 1. What Is Syntax?

Syntax refers to the rules that define how Python code must be written.

Example:

```python
print("Hello, World!")
```

Invalid syntax:

```python
print("Hello, World!"
```

The closing parenthesis is missing, so Python raises a `SyntaxError`.

## 2. Python Is Case-Sensitive

Python treats uppercase and lowercase letters differently.

```python
name = "Ash"
Name = "John"

print(name)
print(Name)
```

Output:

```text
Ash
John
```

`name` and `Name` are two different variables.

## 3. Indentation

Indentation means adding spaces at the beginning of a line.

Python uses indentation to define blocks of code.

```python
if 10 > 5:
    print("10 is greater than 5")
```

Incorrect indentation:

```python
if 10 > 5:
print("10 is greater than 5")
```

This raises an `IndentationError`.

### Indentation Rules

- Use 4 spaces per indentation level.
- Maintain consistent indentation.
- Avoid mixing tabs and spaces.
- Indentation defines code blocks in Python.

Example:

```python
if True:
    print("Level 1")

    if True:
        print("Level 2")

print("Outside the block")
```

## 4. Comments

Comments are notes in code that Python does not execute.

### Single-Line Comments

Use `#` to write comments.

```python
# This is a comment
print("Hello")
```

### Multiple-Line Comments

Python does not have a dedicated multi-line comment syntax. Multiple `#` lines can be used.

```python
# This program
# prints a message
# to the screen

print("Hello")
```

Triple-quoted strings are not technically comments. They create string literals and are commonly used for docstrings.

## 5. Statements and Expressions

### Statement

A statement is an instruction executed by Python.

```python
age = 23
print(age)
```

### Expression

An expression is a combination of values, variables and operators that produces a result.

```python
10 + 5
```

Result: `15`

Another example:

```python
price = 100
total = price * 2

print(total)
```

Here, `price * 2` is an expression, while `total = price * 2` is an assignment statement.

## 6. Line Continuation

Python allows expressions to span multiple lines.

### Using Parentheses

```python
total = (
    100
    + 200
    + 300
)

print(total)
```

Output:

```text
600
```

### Using Backslash

```python
total = 100 + \
        200 + \
        300

print(total)
```

Output:

```text
600
```

Using parentheses is generally preferred because it is easier to read and maintain.

## 7. Naming Conventions

Python has rules for naming variables, functions and classes.

Valid names:

```python
name = "Ash"
user_age = 23
_marks = 90
total2 = 100
```

Invalid names:

```python
# 2name = "Ash"       # Cannot start with a number
# user-name = "Ash"   # Hyphen is not allowed
# class = "Python"    # Reserved keyword
```

### Common Naming Conventions

| Type | Convention | Example |
|---|---|---|
| Variable | snake_case | `user_name` |
| Function | snake_case() | `calculate_total()` |
| Class | PascalCase | `StudentDetails` |
| Constant | UPPER_SNAKE_CASE | `MAX_LIMIT` |

## 8. Keywords

Keywords are reserved words with special meanings in Python.

Examples include:

- `if`
- `else`
- `for`
- `while`
- `def`
- `class`
- `return`
- `True`
- `False`
- `None`

To see the complete keyword list:

```python
import keyword

print(keyword.kwlist)
```

## 9. Common Python Errors

| Error | Meaning |
|---|---|
| SyntaxError | Invalid Python syntax |
| IndentationError | Incorrect indentation |
| NameError | A name is not defined |
| TypeError | An operation is not supported for the given type |

## 10. Practice Tasks

- [ ] Write a program that prints your name and age.
- [ ] Create an example showing Python is case-sensitive.
- [ ] Write an `if` statement using correct indentation.
- [ ] Add single-line and multiple-line comments.
- [ ] Calculate a total using a multi-line expression.
- [ ] Display all Python keywords using the `keyword` module.

---
