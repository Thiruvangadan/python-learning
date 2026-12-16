## 1. Introduction

Conditional statements allow a program to make decisions and execute different blocks of code depending on whether conditions are true or false.

Python provides three main conditional keywords:

- `if`
- `elif`
- `else`

## 2. The `if` Statement

The `if` statement executes a block of code when its condition is true.

Syntax:

```python
if condition:
    # Code executes if condition is True
```

Example:

```python
age = 20

if age >= 18:
    print("You are eligible to vote.")
```

Output:

```text
You are eligible to vote.
```

If the condition is false, the block is skipped.

```python
age = 15

if age >= 18:
    print("You are eligible to vote.")
```

No output is produced.

**Important:** Python uses indentation to identify code blocks. A colon (`:`) is required after the condition.

## 3. The `else` Statement

The `else` statement executes when the preceding `if` condition is false.

Syntax:

```python
if condition:
    # Executes when True
else:
    # Executes when False
```

Example:

```python
age = 16

if age >= 18:
    print("You are eligible.")
else:
    print("You are not eligible.")
```

Output:

```text
You are not eligible.
```

## 4. The `elif` Statement

`elif` means "else if". It allows us to check multiple conditions.

Example:

```python
marks = 82

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")
```

Output:

```text
Grade B
```

Python checks conditions from top to bottom. Once a condition is true, its block executes and the remaining branches are skipped.

## 5. Independent `if` Statements vs `if-elif-else`

Independent `if` statements:

```python
number = 15

if number > 0:
    print("Positive")

if number > 10:
    print("Greater than 10")
```

Output:

```text
Positive
Greater than 10
```

Both conditions are checked independently.

Using `if-elif`:

```python
number = 15

if number > 0:
    print("Positive")
elif number > 10:
    print("Greater than 10")
```

Output:

```text
Positive
```

Only the first matching branch executes.

**Remember:**
- Use independent `if` statements when multiple conditions may all need to execute.
- Use `if-elif-else` when selecting one branch from multiple alternatives.

## 6. Nested Conditional Statements

A conditional statement placed inside another conditional statement is called a nested conditional.

Example:

```python
age = 22
has_id = True

if age >= 18:
    if has_id:
        print("Access granted.")
    else:
        print("Please provide your ID.")
else:
    print("Access denied.")
```

Nested conditions are useful when one decision depends on another decision.

Avoid unnecessary nesting because deeply nested code can become difficult to understand.

## 7. Combining Conditions with Logical Operators

Logical operators can combine multiple conditions.

### Using `and`

Both conditions must be true.

```python
age = 23
has_id = True

if age >= 18 and has_id:
    print("Access granted.")
else:
    print("Access denied.")
```

### Using `or`

At least one condition must be true.

```python
is_weekend = False
is_holiday = True

if is_weekend or is_holiday:
    print("No work today!")
else:
    print("It's a working day.")
```

### Using `not`

Reverses the truth value.

```python
is_blocked = False

if not is_blocked:
    print("Account is active.")
```

## 8. Truthy and Falsy Values

Python allows conditions to evaluate values other than explicit Boolean values.

### Common falsy values

| Value | Boolean result |
|---|---|
| `False` | False |
| `None` | False |
| `0` | False |
| `0.0` | False |
| `""` | False |
| `[]` | False |
| `{}` | False |
| `set()` | False |

Most other values are truthy, including non-empty strings and collections.

Example:

```python
name = ""

if name:
    print("Name provided.")
else:
    print("Name is empty.")
```

Output:

```text
Name is empty.
```

This is useful for checking whether a user has provided information.

## 9. The `pass` Statement

`pass` is a placeholder that performs no action.

It is useful when a block is required syntactically but its implementation is not ready.

```python
age = 20

if age >= 18:
    pass
else:
    print("Not eligible.")
```

## 10. Practical Example — Simple Login System

```python
correct_username = "admin"
correct_password = "python123"

username = input("Enter username: ")
password = input("Enter password: ")

if username == correct_username and password == correct_password:
    print("Login successful!")
elif username != correct_username:
    print("Incorrect username.")
else:
    print("Incorrect password.")
```

This is a basic educational example. Real authentication systems require secure password hashing and other protections.

## 11. Common Mistakes

| Mistake | Explanation |
|---|---|
| Forgetting `:` | Conditional statements require a colon. |
| Incorrect indentation | Indentation defines Python code blocks. |
| Using `=` instead of `==` | Assignment and comparison are different. |
| Using independent `if` statements unnecessarily | Multiple blocks may execute. |
| Incorrect condition order | A broader condition may match first. |
| Assuming `else` is compulsory | `else` is optional. |

## 12. Practice Exercises

1. Ask for age and check eligibility for an 18+ category.
2. Determine whether a number is positive, negative or zero.
3. Ask for marks and display a grade:
   - 90 or above: A
   - 75–89: B
   - 50–74: C
   - Below 50: Fail
4. Check whether a number is even or odd.
5. Create a basic username and password checker.
6. Ask for a username and check whether the input is empty.
7. Ask for three numbers and find the largest.

## 13. Interview Questions

**Q1. What are conditional statements?**

Statements that execute different code blocks depending on conditions.

**Q2. Difference between `if`, `elif` and `else`?**

`if` checks the first condition, `elif` checks additional conditions, and `else` executes when none of the preceding conditions are true.

**Q3. Can we use multiple `elif` statements?**

Yes, multiple `elif` branches are allowed.

**Q4. Can we use `if` without `else`?**

Yes, `else` is optional.

**Q5. What is a nested if statement?**

An `if` statement inside another conditional block.

**Q6. What are truthy and falsy values?**

Truthy values evaluate to true in a Boolean context, while falsy values evaluate to false.

**Q7. What is the purpose of `pass`?**

It acts as a placeholder and performs no operation.

---

## Chapter Summary

In this chapter, we learned:

- `if`, `elif` and `else`
- Independent conditions vs conditional chains
- Nested conditional statements
- Logical operators in conditions
- Truthy and falsy values
- The `pass` statement
