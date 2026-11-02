n = int(input("Check prime: "))
is_prime = []
def isprime(n):
    if n <= 1:
        return False
    for k in range(2, n):
        if n % k == 0:
            return False
    return True

sum_prime = 0
for num in range(1, n+1):
    if isprime(num):
        is_prime.append(num)
        sum_prime += num
print(f"{n} is prime.")
print(f"Primes up to {n}: {is_prime}")
print(f"Sum of primes: {sum_prime}")
