string = input("Enter a string: ")

length = len(string)

if length == 0:
    print("Empty string")
else:
    print("First character:", string[0])
    print("Last character:", string[-1])

    if length % 2 != 0:
        middle = length // 2
        print("Middle character:", string[middle])
    else:
        print("No single middle character (length is even)")