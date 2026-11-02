def isprime(n: int) -> bool:
    if n == 2:
        return True
    if  n <= 1:
        return False
    if n % 2 == 0:
        return False
    
    i = 3
    while i*i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def primechecker(m: int, j: int):
    all_prime = []
    sum_prime = 0
    for k in range(m, j + 1):
        if isprime(k):
            all_prime.append(k)
            sum_prime += k
    if isprime(j):
        return f"Prime numbers in between {m} and {j}: {all_prime} \nNumber or primes: {sum_prime}"
    return f"Prime numbers in between {m} and {j}: {all_prime} \nNumber or primes: {sum_prime}"
print(primechecker(-1, 1))
# print(isprime(9))