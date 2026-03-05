import random

numbers = []

for i in range(50):
    numbers.append(random.randint(1, 30))

print("Original list:", numbers)

unique_list = []

for num in numbers:
    if num not in unique_list:
        unique_list.append(num)

print("List after removing duplicates:", unique_list)