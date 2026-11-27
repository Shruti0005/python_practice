# Find the second-smallest number in a list.

numbers = [3, 9, 2, 8, 4, 5, 6, 1, 9]

smallest_num = numbers[0]
second_smallest_num = numbers[0]

for num in numbers:

    if num < smallest_num:
        second_smallest_num = smallest_num
        smallest_num = num
    
    elif num < second_smallest_num and smallest_num < num:
        second_smallest_num = num
        
print(f"Smallest Number: {smallest_num}")
print(f"Second Smallest Number: {second_smallest_num}")