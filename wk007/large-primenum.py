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

def none_primechecker(j: int):
    all_prime = []
    
    for k in range(2, j + 1):
        if isprime(k):
            all_prime.append(k)
    largest_prime = all_prime[-1]
    if isprime(j):
        return f"{j} is prime \nLargest Primes up to {j}: {largest_prime}"
    return f"{j} is not prime \nLargest Primes up to {j}: {largest_prime}"
print(none_primechecker(1))