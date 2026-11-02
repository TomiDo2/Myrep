Name = input("Insert:")
Name = Name.lower()
is_palindrome = True
alphabet = "abcdefgjijklmnopqrstuvwxyz"
output = ""

for char in Name:
    if char in alphabet:
        output += char

nam_length = len(output)

for items in range(nam_length):
    if output[items] !=  output[nam_length - 1 - items]:
        is_palindrome = False
if is_palindrome:
    print("Palindrome")
else:
    print("Not a Palindrome")



