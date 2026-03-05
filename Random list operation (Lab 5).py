import random

odd_list = []
even_list = []

while len(odd_list) < 5:
    num = random.randint(1, 100)
    if num % 2 != 0:
        odd_list.append(num)

while len(even_list) < 4:
    num = random.randint(1, 100)
    if num % 2 == 0:
        even_list.append(num)

print("Odd number list:", odd_list)
print("Even number list:", even_list)

odd_list[2] = even_list
print("After replacing third element:", odd_list)

flat_list = []
for i in odd_list:
    if type(i) == list:
        for j in i:
            flat_list.append(j)
    else:
        flat_list.append(i)

print("Flattened list:", flat_list)

flat_list.sort()
print("Sorted list:", flat_list)