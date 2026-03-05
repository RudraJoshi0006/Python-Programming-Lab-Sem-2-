onestring = input("Enter the main string: ")
removestring = input("Enter the string to remove: ")

finalstring = ""
i = 0

while i < len(onestring):
    if onestring[i:i+len(removestring)] == removestring:
        i = i + len(removestring)   # Skip the remove string
    else:
        finalstring = finalstring + onestring[i]
        i = i + 1

print("Final string:", finalstring)