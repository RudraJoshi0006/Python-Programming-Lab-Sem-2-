stack = []

while True:
    print("\n--- STACK MENU ---")
    print("1. Push")
    print("2. Pop")
    print("3. Display")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        element = input("Enter element to push: ")
        stack.append(element)
        print("Element pushed successfully.")

    elif choice == 2:
        if len(stack) == 0:
            print("Stack is empty. Cannot pop.")
        else:
            removed = stack.pop()
            print("Popped element:", removed)

    elif choice == 3:
        if len(stack) == 0:
            print("Stack is empty.")
        else:
            print("Stack elements:", stack)

    elif choice == 4:
        print("Exiting program.")
        break

    else:
        print("Invalid choice. Try again.")