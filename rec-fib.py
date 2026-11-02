def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

n = 2
m = fibonacci(n)

if fibonacci(n) >= 0:
    print(f"The Fibonacci number at position {n} is {m}")



# print(fibonacci(0))
