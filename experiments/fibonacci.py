import time

from ucb import trace


@trace
def fib(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n - 2) + fib(n - 1)


@trace
def fast_fib(n, cache={}):
    if n in cache:
        return cache[n]

    if n <= 1:
        return n

    cache[n] = fast_fib(n - 2, cache) + fast_fib(n - 1, cache)
    return cache[n]


# start = time.perf_counter()
# print(fib(100))
# end = time.perf_counter()
#
# print(f"fib took: {end - start:.6f} seconds")
#
# start = time.perf_counter()
# print(fast_fib(100))
# end = time.perf_counter()
#
# print(f"fast_fib took: {end - start:.6f} seconds")
