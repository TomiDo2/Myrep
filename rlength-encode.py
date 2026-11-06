# def rle_encode(text):
#     i = 0
#     letnum = {}
#     while i < len(text):
#         if text[i] in letnum:
#             letnum[text[i]] += 1
#         else:
#             letnum[text[i]] = 1
#         i += 1
#     code = ""
#     for key, value in letnum.items():
#         code += "".join(f"{key}{value}")
#     return code

# # text = "aaabbc"
# print(rle_encode("abcdefghaaa"))


def rle_encode(text):