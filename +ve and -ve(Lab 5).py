import random

numbers = []

for i in range(30):
    numbers.append(random.randint(-50, 50))

print("Original list:", numbers)

positive = []
negative = []

for num in numbers:
    if num >= 0:
        positive.append(num)
    else:
        negative.append(num)

print("Positive numbers:", positive)
print("Negative numbers:", negative)