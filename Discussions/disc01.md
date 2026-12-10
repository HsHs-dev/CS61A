# Discussion 1: Control, Environment Diagrams

## Q1: Race

```python
race(50, 65)
```

## Q2: Fizzbuzz

```python
def fizzbuzz(n):
    """
    >>> result = fizzbuzz(16)
    1
    2
    fizz
    4
    buzz
    fizz
    7
    8
    fizz
    buzz
    11
    fizz
    13
    14
    fizzbuzz
    16
    >>> print(result)
    None
    """
    "*** YOUR CODE HERE ***"

    i = 1
    while i <= n:
        if i % 3 == 0 and i % 5 == 0:
            print('fizzbuzz')
        elif i % 3 == 0:
            print('fizz')
        elif i % 5 == 0:
            print('buzz')
        else:
            print(i)
        i += 1

result = fizzbuzz(16)
```

## Q3: Is Prime?

```python
def is_prime(n):
    """
    >>> is_prime(10)
    False
    >>> is_prime(7)
    True
    >>> is_prime(1) # one is not a prime number!!
    False
    """
    "*** YOUR CODE HERE ***"

    if n <= 1:
        return False

    x = n // 2
    while x > 1:
        if n % x == 0:
            return False
        x -= 1
    return True
```

## Q4: Unique Digits

```python
def unique_digits(n):
    """Return the number of unique digits in positive integer n.

    >>> unique_digits(8675309) # All are unique
    7
    >>> unique_digits(13173131) # 1, 3, and 7
    3
    >>> unique_digits(101) # 0 and 1
    2
    """
    "*** YOUR CODE HERE ***"
    digit = 0
    seen = 0
    while digit < 10:
        if has_digit(n, digit):
            seen += 1
        digit += 1
    return seen


def has_digit(n, k):
    """Returns whether k is a digit in n.

    >>> has_digit(10, 1)
    True
    >>> has_digit(12, 7)
    False
    """
    assert k >= 0 and k < 10
    "*** YOUR CODE HERE ***"

    while n > 0:
        digit = n % 10
        if k == digit:
            return True
        n = n // 10
    return False
```

## Q5: Bottles

1. What determines how many different frames appear in an environment diagram?
   b) The number of call expressions in the code

2) What happens to the return value of pass_it(bottles)?
   d) None of the above

3) What effect does the line bottles = 98 have on the global frame?
   c) It has no effect on the global frame.

## Q6: Double Trouble

Nah
