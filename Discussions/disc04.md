# Discussion 4: Tree Recursion

## Q1: Insect Combinatorics

```python
def paths(m, n):
    """Return the number of paths from one corner of an
    M by N grid to the opposite corner.

    >>> paths(2, 2)
    2
    >>> paths(5, 7)
    210
    >>> paths(117, 1)
    1
    >>> paths(1, 157)
    1
    """
    "*** YOUR CODE HERE ***"

    def move(x, y):
        if x == m and y == n:
            return 1
        elif x >= m:
            return move(x, y + 1)
        elif y >= n:
            return move(x + 1, y)
        else:
            return move(x + 1,  y) + move(x, y + 1)

    return move(1, 1)
# if we started from (m, n) and downwards we will have a much simpler version because we won't have to check for bounds
```

## Q2: Max Product

```python
def max_product(s):
    """Return the maximum product of non-consecutive elements of s.

    >>> max_product([10, 3, 1, 9, 2])   # 10 * 9
    90
    >>> max_product([5, 10, 5, 10, 5])  # 5 * 5 * 5
    125
    >>> max_product([])                 # The product of no numbers is 1
    1
    """

    if not s:
        return 1

    return max(s[0] * max_product(s[2:]), max_product(s[1:]))
```

## Q3: Sum Fun

```python
def sums(n, m):
    """Return lists that sum to n containing positive numbers up to m that
    have no adjacent repeats.

    >>> sums(5, 1)
    []
    >>> sums(5, 2)
    [[2, 1, 2]]
    >>> sums(5, 3)
    [[1, 3, 1], [2, 1, 2], [2, 3], [3, 2]]
    >>> sums(5, 5)
    [[1, 3, 1], [1, 4], [2, 1, 2], [2, 3], [3, 2], [4, 1], [5]]
    >>> sums(6, 3)
    [[1, 2, 1, 2], [1, 2, 3], [1, 3, 2], [2, 1, 2, 1], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    """
    if n < 0:
        return []
    if n == 0:
        sums_to_zero = []  # The only way to sum to zero using positives
        return [sums_to_zero]  # Return a list of all the ways to sum to zero
    result = []
    for k in range(1, m + 1):
        result = result + [
            [k] + rest for rest in sums(n - k, m) if rest == [] or k != rest[0]
        ]
    return result
```
