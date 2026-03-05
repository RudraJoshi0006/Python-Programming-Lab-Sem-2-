str1 = input("Enter the main string: ")
str2 = input("Enter the string to search: ")

if str2 in str1:
    print("Yes, the second string is present in the first string.")
else:
    print("No, the second string is not present in the first string.")