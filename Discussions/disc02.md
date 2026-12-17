# Discussion 2: Environment Diagrams, Higher-Order Functions

## Q1: Warm Up

```python
>>> result = (lambda x: 2 * (lambda x: 3)(4) * x)(5)
>>> result
30
```

## Q2: Make Keeper

```python
def make_keeper(n):
    """Returns a function that takes one parameter cond and prints
    out all integers 1..i..n where calling cond(i) returns True.

    >>> def is_even(x): # Even numbers have remainder 0 when divided by 2.
    ...     return x % 2 == 0
    >>> make_keeper(5)(is_even)
    2
    4
    >>> make_keeper(5)(lambda x: True)
    1
    2
    3
    4
    5
    >>> make_keeper(5)(lambda x: False)  # Nothing is printed
    """
    "*** YOUR CODE HERE ***"
    def result(cond):
        i = 1
        while i <= n:
            if cond(i):
                print(i)
            i += 1

    return result
```

## Q3: Digit Finder

```python
def find_digit(k):
    """Returns a function that returns the kth digit of x.

    >>> find_digit(2)(3456)
    5
    >>> find_digit(2)(5678)
    7
    >>> find_digit(1)(10)
    0
    >>> find_digit(4)(789)
    0
    """
    assert k > 0
    "*** YOUR CODE HERE ***"

    def finder(n):
        i = 0
        digit = 0
        while i < k:
            digit = n % 10
            n //= 10
            i += 1
        return digit

    return finder
```

## Q4: Match Maker

```python
def match_k(k):
    """Returns a function that checks if digits k apart match.

    >>> match_k(2)(1010)
    True
    >>> match_k(2)(2010)
    False
    >>> match_k(1)(1010)
    False
    >>> match_k(1)(1)
    True
    >>> match_k(1)(2111111111111111)
    False
    >>> match_k(3)(123123)
    True
    >>> match_k(2)(123123)
    False
    """

    def check(x):
        while x // (10**k) > 0:
            right = x % 10
            left = (x // 10**k) % 10
            if left != right:
                return False
            x //= 10
        return True

    return check
```
