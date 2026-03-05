food = [("Pizza",250),("Burger",120),("Pasta",200),("Sandwich",80)]

food.sort(key=lambda x: x[1], reverse=True)

print("Sorted list:", food)