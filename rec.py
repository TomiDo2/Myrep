def digit_sum(n):
    m = n % 10
    n = n // 10
    # print(m)
    # print(n)
    if n == 0:
        return m
    return m + digit_sum(n)
print(digit_sum(1234))


def reverse_text(text):
    n = len(text)
    k = len(text)-1
    if k == 0:
        return text

    m = text[n]
    return m + reverse_text(text[k])
print(reverse_text("abc") )