# Find the largest and smallest number without using max() and min().
numbers = [9, 2, 33, 4, 12, 5, 11, 20, 15, 40]

largest_num = numbers[0]
smallest_num = numbers[0]

for num in numbers:

    if num > largest_num:
        largest_num = num

print(f"Largest number: {largest_num}")


for num in numbers:

    if num < smallest_num:
        smallest_num = num

print(f"Smallest number: {smallest_num}")