# Add a new item only if it is not already present in the list.

item = ["milk", "salt", "banana", "orange", "sugar"]

new_item = input("Enter new item: ").lower()

if new_item in item:
    print("Already present in the list.")
    print(item)

else:
    item.append(new_item)
    print("Added new item in the list.")
    print(item)
