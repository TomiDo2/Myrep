# full_dot = '●'
# empty_dot = '○'

# def create_character(name, strength, intelligence, charisma):
#     if not isinstance(name, str):
#         return "The character name should be a string"
#     elif name == "":
#         return "The character should have a name"
#     elif len(name) > 10:
#         return "The character name is too long"
#     elif " " in name:
#         return "The character name should not contain spaces"
#     elif type(strength) != int or type(intelligence) != int or type(charisma) != int:
#         return "All stats should be integers"
#     elif strength < 1 or intelligence < 1 or charisma < 1:
#         return "All stats should be no less than 1"
#     elif strength > 4 or intelligence > 4 or charisma > 4:
#         return "All stats should be no more than 4"
#     elif strength + intelligence + charisma != 7:
#         return "The character should start with 7 points"
#     else:

#         strength_filldot = strength * full_dot
#         strength_hollowdot = empty_dot * (10 - strength)
#         strength_bar = strength_filldot + strength_hollowdot
        
#         INT_filldot = intelligence * full_dot
#         INT_hollowdot = empty_dot * (10 - intelligence)
#         INT_bar = INT_filldot + INT_hollowdot
        
#         char_filldot = charisma * full_dot
#         char_hollowdot = empty_dot * (10 - charisma)
#         char_bar = char_filldot + char_hollowdot

#         full_sheet = f"{name}\nSTR {strength_bar}\nINT {INT_bar}\nCHA {char_bar}"
#         return full_sheet
# print(create_character(5, 4, 2, 1))
