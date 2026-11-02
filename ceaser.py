alphabet = "abcdefghijklmnopqrstuvwxyz"
shift = int(input("Number of shift(s):"))
text = input("Text:")
Mode = str.lower(input("Mode:"))
def ceasar(text, shift):
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    encrypted_text = text.translate(translation_table)
    return encrypted_text
if Mode == "encrypt":
    print(ceasar(text, shift))
elif Mode == "decrypt":
    shift = -shift
    print(ceasar(text, shift))