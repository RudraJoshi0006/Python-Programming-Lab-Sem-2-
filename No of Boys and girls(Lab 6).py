lst = [("Rahul","Aman"), "Riya", "Sneha", ("Arjun","Karan"), "Pooja"]

boys = 0
girls = 0

for ele in lst:
    if isinstance(ele, tuple):
        boys += len(ele)
    else:
        girls += 1

print("Number of boys:", boys)
print("Number of girls:", girls)