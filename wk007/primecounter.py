def isprime(n: int) -> bool:
    if n == 2:
        return True
    if  n <= 1 or n % 2 == 0:
        return False
    i = 3
    while i*i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def primechecker(j: int):
    all_prime = []
    # sum_prime = 0
    for k in range(2, j + 1):
        if isprime(k):
            all_prime.append(k)
    if isprime(j):
        return f"{j} is prime \nPrimes up to {j}: {all_prime} \nNumber or primes: {len(all_prime)}"
    return f"{j} is not prime \nPrimes up to {j}: {all_prime} \nNumber or primes: {len(all_prime)}"
        # sum_prime += k
print(primechecker(9))
# print(isprime(9))