from datetime import date

d1 = (5,2,2024)
d2 = (4,3,2024)

date1 = date(d1[2], d1[1], d1[0])
date2 = date(d2[2], d2[1], d2[0])

days = abs((date2 - date1).days)

print("Number of days between dates:", days)