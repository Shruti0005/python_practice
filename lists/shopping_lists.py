# Create a shopping list and allow the user to add one item and remove another.

shopping_list = []

while True:
    print("1. Add item")
    print("2. Remove item")
    print("3. View shopping list")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item name: ").strip()
        shopping_list.append(item)
        print("Item added successfully.")

    elif choice == "2":
        item = input("Enter item to remove: ").strip()

        if item in shopping_list:
            shopping_list.remove(item)
            print("Item removed successfully.")
        else:
            print("Item not found.")

    elif choice == "3":
        print("Shopping list:", shopping_list)

    elif choice == "4":
        print("Final shopping list:", shopping_list)
        break

    else:
        print("Invalid choice. Try again.")