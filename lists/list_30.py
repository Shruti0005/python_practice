# Rotate a list one position to the right.

numbers = [1, 2, 3, 4, 5]

if len(numbers) > 1:

    first_num = numbers.pop()
    numbers.insert(0, first_num)
    
print(numbers)