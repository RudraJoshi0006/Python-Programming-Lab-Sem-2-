fahrenheit = [32, 68, 77, 104, 122]

print("Fahrenheit list:", fahrenheit)

celsius = []

for f in fahrenheit:
    c = (f - 32) * 5 / 9
    celsius.append(c)

print("Celsius list:", celsius)