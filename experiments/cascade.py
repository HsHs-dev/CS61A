def cascade(n):
    print(n)
    if n > 10:
        cascade(n // 10)
        print(n)


def f_then_g(f, g, n):
    if n:
        f(n)
        g(n)


grow = lambda n: f_then_g(grow, print, n // 10)
shrink = lambda n: f_then_g(print, shrink, n // 10)


def inverse_cascade(n):
    grow(n)
    print(n)
    shrink(n)


# cascade(123456789)
inverse_cascade(123456789)
