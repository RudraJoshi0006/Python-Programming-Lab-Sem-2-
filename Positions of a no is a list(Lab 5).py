import random

numbers = []

for i in range(20):
    numbers.append(random.randint(1, 20))

print("Generated list:", numbers)

num = int(input("Enter number to search: "))

print("Positions of number:")
for i in range(len(numbers)):
    if numbers[i] == num:
        print(i)