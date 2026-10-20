# Create a list of fruits and check whether given element exists in the list.

fruits = ["Apple", "Strawberry", "Peach", "Pear"]
given_fruit = input("Enter fruit name: ")

if given_fruit in fruits:
    print(f"{given_fruit} exists in the list.")

else:
    print(f"{given_fruit} not exists in the list.")