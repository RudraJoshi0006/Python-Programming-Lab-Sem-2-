lst = [(),("Rahul",),(),("Aman","Riya"),()]

new_list = []

for i in lst:
    if i != ():
        new_list.append(i)

print(new_list)