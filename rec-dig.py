def sum_digits(n):
    k = n % 10
    n = n//10
    if n == 0:
        return k
    return k + sum_digits(n)

n = 1234
m = sum_digits(n)

if sum_digits(n):
    print(f"The sum of the digits of {n} is {m}")


#print(sum_digits(9))