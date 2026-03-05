string = input("Enter a string: ")

alphabets = 0
digits = 0

for ch in string:
    if ('A' <= ch <= 'Z') or ('a' <= ch <= 'z'):
        alphabets += 1
    elif '0' <= ch <= '9':
        digits += 1

print("Number of alphabets:", alphabets)
print("Number of digits:", digits)