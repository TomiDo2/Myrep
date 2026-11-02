def sum_natural(n: int):
    if n > 0 and isinstance(n, int):
        if n == 1:
            return 1
        return n + sum_natural(n-1)
    return "Not a Natural number"

n = -4
res = sum_natural(n)


if isinstance(res, int):
    print(f"The sum of natural numbers up to {n} is {res}")
