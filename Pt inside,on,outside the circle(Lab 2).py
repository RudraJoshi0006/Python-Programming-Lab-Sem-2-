# Method 1:
# x = int(input("Enter x-coordinate of center: "))
# y = int(input("Enter y-coordinate of center: "))
# r = int(input("Enter radius: "))
#
# px = int(input("Enter x-coordinate of point: "))
# py = int(input("Enter y-coordinate of point: "))
#
# d = (px - x)**2 + (py - y)**2
# r2 = r**2
#
# if d < r2:
#     print("Point lies inside the circle")
# elif d == r2:
#     print("Point lies on the circle")
# else:
#     print("Point lies outside the circle")


# Method 2: Using sqrt() and pow()
import math

x = int(input("Enter x-coordinate of center: "))
y = int(input("Enter y-coordinate of center: "))
r = int(input("Enter radius: "))

px = int(input("Enter x-coordinate of point: "))
py = int(input("Enter y-coordinate of point: "))

distance = math.sqrt(pow(px - x, 2) + pow(py - y, 2))

if distance < r:
    print("Point lies inside the circle")
elif distance == r:
    print("Point lies on the circle")
else:
    print("Point lies outside the circle")