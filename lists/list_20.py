# Find the second-largest number in a list.

numbers = [3, 9, 2, 8, 4, 5, 6, 1, 9]

largest_num = numbers[0]
second_largest_num = numbers[0]

for num in numbers:

    if num > largest_num:
        second_largest_num = largest_num
        largest_num = num
    
    elif num > second_largest_num and largest_num > num:
        second_largest_num = num
        
print(f"Largest Number: {largest_num}")
print(f"Second Largest Number: {second_largest_num}")
