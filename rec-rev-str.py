def reverse_string(text):
    if len(text) <= 1:
        return text
    if len(text) >= 2:
        return reverse_string(text[1:]) + text[0]

text = "python"
m = reverse_string(text)

if reverse_string(text):
    print(f"The reverse of {text} is {m}")
