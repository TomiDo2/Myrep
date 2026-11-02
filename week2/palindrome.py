x = input("Ceck if palindrome: ")
Palindrome = True
n = len(x)

for i in range(n):
    if x[i] != x[n-1-i]:
        Palindrome = False

if Palindrome:
    print("Palindrome")
else:
    print("Not a Palindrome")