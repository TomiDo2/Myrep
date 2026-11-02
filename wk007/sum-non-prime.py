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
    sum_noneprime = 0
    for k in range(2, j + 1):
        if not isprime(k):
            all_prime.append(k)
            sum_noneprime += k
    if not isprime(j):
        return f"{j} is not prime \nPrimes up to {j}: {all_prime} \nNumber or primes: {sum_noneprime}"
    return f"{j} is prime \nPrimes up to {j}: {all_prime} \nNumber or primes: {sum_noneprime}"

print(none_primechecker(10))