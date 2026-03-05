students = [(1,"Rahul",19),(2,"Aman",20),(3,"Riya",18)]

roll = []
name = []
age = []

for s in students:
    roll.append(s[0])
    name.append(s[1])
    age.append(s[2])

print("Roll numbers:", roll)
print("Names:", name)
print("Ages:", age)