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

def primechecker(j: int):
    divisors_of_j = []
    for k in range(1, j + 1):
        if j % k == 0:
            divisors_of_j.append(k)

    if isprime(j):
        return f"{j} is prime \nDivisors of {j}: {divisors_of_j} \nNumber of divisors: {len(divisors_of_j)}"
    return f"{j} is not prime \nDivisors of {j}: {divisors_of_j} \nNumber of divisors: {len(divisors_of_j)}"
print(primechecker(10))