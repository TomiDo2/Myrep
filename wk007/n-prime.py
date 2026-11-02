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

def none_primechecker(f: int):
    all_prime = []
    sum_prime = 0
    j = 2
    while len(all_prime) < f:
        if isprime(j):
            all_prime.append(j)
            sum_prime += j
        j += 1
    if isprime(j):
        return f"First {f} prime numbers: {all_prime} \nSum of primes: {sum_prime}"
    return f"First {f} prime numbers: {all_prime} \nSum of primes: {sum_prime}"

print(none_primechecker(3))