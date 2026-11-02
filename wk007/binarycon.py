def binary_converter(input):
    bin = ""
    rem = input
    while rem > 0:
        binary = rem % 2
        bin = str(binary) + bin
        rem = rem // 2 
    return bin 

print(binary_converter(10))