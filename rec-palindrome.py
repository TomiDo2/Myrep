def is_palindrome(text):
    if len(text) <= 1:
        return text
    if len(text) >= 2:
        return is_palindrome(text[1:]) + text[0]

text = "madam"
m = is_palindrome(text)

if is_palindrome(text) == text:
    print(f"{text} is a palindrome.")
else:
    print(f"{text} is not a palindrome.")