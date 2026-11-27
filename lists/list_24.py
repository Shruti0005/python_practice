# Find all elements that appear more than once.

numbers = [3, 4, 2, 2, 1, 9, 10, 1, 5, 8]
duplicates = []

for num in numbers:
        
    if numbers.count(num) > 1 and num not in duplicates:
        duplicates.append(num)
        
print(duplicates)