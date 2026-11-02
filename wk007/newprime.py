def isprime(n: int) -> bool:
    if n == 2:
        return True

    if n <= 1 or n % 2 == 0:
        return False

    i = 3
    while i < n:
        if n % i == 0:
            return False
        i += 2
    return True
def prime_checker(n: int):
    prime = []
    prime_total = 0
    for i in range(n):
        if isprime(i):
            prime.append(i)
        prime_total += 1
    return (f"Prime check = {prime}, Total prime = {prime_total}, {n} is")

print(prime_checker(10))




# def isprime(n: int) -> bool:
#   if n <= 1:
#     return False
#   for i in range(2, int(n**0.5) + 1):
#     if n % i == 0:
#       return False
#   return True