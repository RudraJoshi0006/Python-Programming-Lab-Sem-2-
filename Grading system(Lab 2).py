m1 = int(input("Enter marks of subject 1(Enter -1 for absent): "))
m2 = int(input("Enter marks of subject 2(Enter -1 for absent): "))
m3 = int(input("Enter marks of subject 3(Enter -1 for absent): "))

result = "PASS"

if m1 != -1 and m1 <= 39:
    result = "FAIL"
elif m2 != -1 and m2 <= 39:
    result = "FAIL"
elif m3 != -1 and m3 <= 39:
    result = "FAIL"

if m1 == -1 and m2 == -1 and m3 == -1:
    result = "NO RESULT"

print("Result:", result)

if m1 == -1:
    print("Subject 1 Grade:N/A")
elif m1 <= 39:
    print("Subject 1 Grade: F")
elif m1 <= 44:
    print("Subject 1 Grade: P")
elif m1 <= 49:
    print("Subject 1 Grade: C")
elif m1 <= 54:
    print("Subject 1 Grade: B")
elif m1 <= 59:
    print("Subject 1 Grade: B+")
elif m1 <= 69:
    print("Subject 1 Grade: A")
elif m1 <= 79:
    print("Subject 1 Grade: A+")
else:
    print("Subject 1 Grade: O")
    
if m2 == -1:
    print("Subject 2 Grade:N/A")
elif m2 <= 39:
    print("Subject 2 Grade: F")
elif m2 <= 44:
    print("Subject 2 Grade: P")
elif m2 <= 49:
    print("Subject 2 Grade: C")
elif m2 <= 54:
    print("Subject 2 Grade: B")
elif m2 <= 59:
    print("Subject 2 Grade: B+")
elif m2 <= 69:
    print("Subject 2 Grade: A")
elif m2 <= 79:
    print("Subject 2 Grade: A+")
else:
    print("Subject 2 Grade: O")
    
if m3 == -1:
    print("Subject 3 Grade:N/A")
elif m3 <= 39:
    print("Subject 3 Grade: F")
elif m3 <= 44:
    print("Subject 3 Grade: P")
elif m3 <= 49:
    print("Subject 3 Grade: C")
elif m3 <= 54:
    print("Subject 3 Grade: B")
elif m3 <= 59:
    print("Subject 3 Grade: B+")
elif m3 <= 69:
    print("Subject 3 Grade: A")
elif m3 <= 79:
    print("Subject 3 Grade: A+")
else:
    print("Subject 3 Grade: O")
    
total = 0
count = 0

if m1 != -1:
    total += m1
    count += 1

if m2 != -1:
    total += m2
    count += 1

if m3 != -1:
    total += m3
    count += 1

if count == 0:
    average = 0
else:
    average = total / count

print("Total:", total)
print("Average:", average)