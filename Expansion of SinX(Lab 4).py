import math

x = float(input("Enter the angle in degrees: "))

x = x * 3.14159 / 180

n = int(input("Enter number of terms: "))

sinx = 0
sign = 1

for i in range(n):
    power = 2*i + 1
    term = (x ** power) / math.factorial(power)
    sinx = sinx + sign * term
    sign = -sign 

print("sin(x) =", sinx)