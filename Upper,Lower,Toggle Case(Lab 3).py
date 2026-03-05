string = input("Enter a string: ")

lower_result = ""
upper_result = ""
toggle_result = ""

for ch in string:
    
    if 'A' <= ch <= 'Z':
        lower_result += chr(ord(ch) + 32)
    else:
        lower_result += ch

    if 'a' <= ch <= 'z':
        upper_result += chr(ord(ch) - 32)
    else:
        upper_result += ch

    if 'A' <= ch <= 'Z':
        toggle_result += chr(ord(ch) + 32)
    elif 'a' <= ch <= 'z':
        toggle_result += chr(ord(ch) - 32)
    else:
        toggle_result += ch


print("Lowercase:", lower_result)
print("Uppercase:", upper_result)
print("Toggle Case:", toggle_result)