list1 = [10, 20, 30, 40, 50]
list2 = [20, 40]

list3 = [x for x in list1 if x not in list2]

print("First list:", list1)
print("Second list:", list2)
print("Third list:", list3)