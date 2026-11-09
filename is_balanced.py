def is_balanced(text) -> bool:
    dic = {"(":")", "[": "]", "{":"}"}
    stack = []
    # for m, n in dic.items():
    #     for char in text:
    for char in text:
        if char in dic.keys():
            stack.append(char)
        elif char in dic:
            if len(stack) == 0:
                return False
            last_stack = stack.pop()
            
    #return stack


print(is_balanced("(a + b) * [c - d]"))
        