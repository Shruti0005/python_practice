# Remove all duplicate elements from a list while preserving the original order.

numbers = [3, 4, 3, 2, 1, 9, 10, 4, 5, 8]
new_list = []

for num in numbers:
    
    if num not in new_list:
        new_list.append(num)

print(new_list)