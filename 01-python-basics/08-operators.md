## 1. Introduction

Operators are symbols or keywords used to perform operations on values and variables.

```python
a = 10
b = 5

print(a + b)  # Addition
print(a > b)  # Comparison
```

Python has several categories of operators:

1. Arithmetic operators
2. Assignment operators
3. Comparison operators
4. Logical operators
5. Identity operators
6. Membership operators
7. Bitwise operators

## 2. Arithmetic Operators

Arithmetic operators perform mathematical calculations.

| Operator | Meaning | Example | Result |
|---|---|---|---:|
| `+` | Addition | `10 + 3` | 13 |
| `-` | Subtraction | `10 - 3` | 7 |
| `*` | Multiplication | `10 * 3` | 30 |
| `/` | True division | `10 / 3` | 3.333... |
| `//` | Floor division | `10 // 3` | 3 |
| `%` | Remainder | `10 % 3` | 1 |
| `**` | Exponentiation | `10 ** 3` | 1000 |

### Division (`/`)

Returns a floating-point result.

```python
print(10 / 2)  # 5.0
print(7 / 2)   # 3.5
```

### Floor Division (`//`)

Rounds the result down towards negative infinity.

```python
print(10 // 3)  # 3
print(7 // 2)   # 3
print(-7 // 2)  # -4
```

### Modulus (`%`)

Returns the remainder after division.

```python
print(10 % 3)  # 1
print(10 % 2)  # 0
```

A common use is checking whether a number is even or odd.

```python
number = 8
print(number % 2 == 0)  # True
```

### Exponentiation (`**`)

Calculates powers.

```python
print(2 ** 3)  # 8
print(5 ** 2)  # 25
```

## 3. Assignment Operators

Assignment operators assign values or update existing variables.

| Operator | Example | Equivalent |
|---|---|---|
| `=` | `x = 10` | Assign 10 |
| `+=` | `x += 5` | `x = x + 5` |
| `-=` | `x -= 5` | `x = x - 5` |
| `*=` | `x *= 5` | `x = x * 5` |
| `/=` | `x /= 5` | `x = x / 5` |
| `//=` | `x //= 5` | `x = x // 5` |
| `%=` | `x %= 5` | `x = x % 5` |
| `**=` | `x **= 2` | `x = x ** 2` |

Example:

```python
balance = 1000

balance += 500
print(balance)  # 1500

balance -= 200
print(balance)  # 1300
```

## 4. Comparison Operators

Comparison operators compare values and return a Boolean result (`True` or `False`).

| Operator | Meaning |
|---|---|
| `==` | Equal to |
| `!=` | Not equal to |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal to |
| `<=` | Less than or equal to |

Example:

```python
age = 23

print(age == 18)  # False
print(age > 18)   # True
print(age != 20)  # True
```

**Important difference:**

- `=` assigns a value.
- `==` compares two values.

## 5. Logical Operators

Logical operators combine conditions or reverse a truth value.

| Operator | Meaning |
|---|---|
| `and` | Both conditions must be truthy |
| `or` | At least one condition must be truthy |
| `not` | Reverses the truth value |

### `and`

```python
age = 23
has_id = True

print(age >= 18 and has_id)  # True
```

Both conditions must be true for the expression to be true.

### `or`

```python
is_weekend = False
is_holiday = True

print(is_weekend or is_holiday)  # True
```

At least one condition must be true.

### `not`

```python
is_logged_in = True

print(not is_logged_in)  # False
```

Reverses the truth value.

## 6. Identity Operators

Identity operators check whether two variables refer to the same object.

- `is`
- `is not`

Example:

```python
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)  # True
print(a is c)  # False
print(a == c)  # True
```

### `==` vs `is`

| Operator | Checks |
|---|---|
| `==` | Whether values are equal |
| `is` | Whether references point to the same object |

Use `is None` when checking for `None`.

```python
result = None

print(result is None)  # True
```

## 7. Membership Operators

Membership operators check whether an item exists inside a collection or sequence.

- `in`
- `not in`

Example:

```python
languages = ["Python", "Java", "JavaScript"]

print("Python" in languages)      # True
print("C++" in languages)         # False
print("C++" not in languages)    # True
```

They also work with strings:

```python
message = "Python is easy"

print("Python" in message)  # True
print("Java" in message)    # False
```

## 8. Bitwise Operators

Bitwise operators perform operations on individual binary bits of integers.

| Operator | Name | Meaning |
|---|---|---|
| `&` | AND | 1 when both bits are 1 |
| `|` | OR | 1 when either bit is 1 |
| `^` | XOR | 1 when bits are different |
| `~` | NOT | Inverts bits |
| `<<` | Left shift | Shifts bits left |
| `>>` | Right shift | Shifts bits right |

Example:

```python
a = 5
b = 3

print(a & b)  # 1
print(a | b)  # 7
print(a ^ b)  # 6
print(a << 1) # 10
print(a >> 1) # 2
```

Binary representation:

```text
5 = 0101
3 = 0011

AND:
    0101
    0011
    ----
    0001 = 1
```

Bitwise operators are useful in low-level programming, flags, permissions and certain optimization tasks.

## 9. Operator Precedence

Operator precedence determines which operation is performed first when an expression contains multiple operators.

Example:

```python
result = 10 + 5 * 2

print(result)  # 20
```

Multiplication happens before addition.

Simplified precedence order, from higher to lower:

| Priority | Operators |
|---|---|
| 1 | `()` |
| 2 | `**` |
| 3 | Unary `+`, `-`, `~` |
| 4 | `*`, `/`, `//`, `%` |
| 5 | `+`, `-` |
| 6 | `<<`, `>>` |
| 7 | `&`, `^`, `|` |
| 8 | Comparisons, `in`, `is` |
| 9 | `not` |
| 10 | `and` |
| 11 | `or` |

Use parentheses when you want to make the evaluation order clear.

```python
result = (10 + 5) * 2

print(result)  # 30
```

## 10. Short-Circuit Evaluation

Python may stop evaluating a logical expression once its result is already determined.

With `and`:

```python
age = 15

result = age >= 18 and 10 / 0 > 1

print(result)  # False
```

The first condition is false, so Python does not evaluate the second condition.

With `or`:

```python
is_admin = True

result = is_admin or 10 / 0 > 1

print(result)  # True
```

The first condition is true, so Python does not evaluate the second condition.

**Important:** `and` and `or` can return operand values, not just Boolean values.

```python
print(0 or 25)            # 25
print("Python" and "Java") # Java
```

## 11. Common Mistakes

| Mistake | Correct understanding |
|---|---|
| Using `=` instead of `==` | `=` assigns; `==` compares. |
| Assuming `//` truncates towards zero | It rounds down towards negative infinity. |
| Confusing `%` with percentage | `%` returns the remainder. |
| Using `is` for ordinary value comparison | Use `==` for value equality. |
| Assuming `and` and `or` always return Booleans | They can return operand values. |
| Ignoring operator precedence | Use parentheses when needed. |

## 12. Practice Exercises

1. Ask for two numbers and display their sum, product and remainder.
2. Check whether an integer is even or odd using `%`.
3. Check whether a user is eligible for an 18+ category.
4. Check whether `"Python"` exists in a list using `in`.
5. Create two lists with identical contents and compare `==` and `is`.
6. Predict the output of `10 + 2 * 3 ** 2`.
7. Predict the output of `False and 100 / 0`.

## 13. Interview Questions

**Q1. What are operators in Python?**

Symbols or keywords used to perform operations on values and variables.

**Q2. Difference between `/` and `//`?**

`/` performs true division and returns a float. `//` performs floor division.

**Q3. Difference between `=` and `==`?**

`=` assigns a value; `==` checks equality.

**Q4. Difference between `and` and `or`?**

`and` requires both operands to be truthy; `or` requires at least one.

**Q5. Difference between `==` and `is`?**

`==` compares values; `is` checks object identity.

**Q6. What are membership operators?**

`in` and `not in` check whether an item exists in a collection or sequence.

**Q7. What is operator precedence?**

The order in which Python evaluates operators in an expression.

**Q8. What is short-circuit evaluation?**

Python stops evaluating a logical expression once the final result is already determined.

---

## Chapter Summary

In this chapter, we learned:

- Arithmetic operators
- Assignment operators
- Comparison operators
- Logical operators
- Identity operators
- Membership operators
- Bitwise operators
- Operator precedence
- Short-circuit evaluation
