def power(base, exponent):
    if base < 1:
        return base
    if exponent > 0:
        return base * power(base, exponent-1)
    return 1

base = 4
exponent = 4
k = power(base, exponent)



if power(base, exponent):
    print(f"{base} raised to the power of {exponent} is {k}")
