word = input("Enter a word: ")

is_palindrome = True
n = len(word)

for i in range(n):
    if word[i] != word[n - 1 - i]:
        is_palindrome = False

if is_palindrome:
    print(word, "is a palindrome")
else:
    print(word, "is not a palindrome")