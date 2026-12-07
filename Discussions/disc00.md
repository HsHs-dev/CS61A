# Discussion 0: Getting Started

## Part 2: Solve a problem together (not really together)

I came up with 8 function calls:

```python
h(g(g(5)), h(f(f(f(5))), f(5)))
```

I discussed the solution with chatGPT and it stated that there is a better solution with 7 function calls if I replaced the outer `h()` with `g()`:

```python
g(h(g(5), g(g(f(f(5))))))
```
