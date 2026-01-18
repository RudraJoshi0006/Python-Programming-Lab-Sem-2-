a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
c=int(input("Enter the third number:"))
if a>b and a>c:
    print("First no is largest")
elif b>a and b>c:
    print("Second no is largest")
else:
    print("Third no is largest")  
if a<b and a<c:
    print("First no is smallest")
elif b<a and b<c:
    print("Second no is smallest")
else:
    print("Third no is smallest")       