# Rotate a list one position to the left.

numbers = [1, 2, 3, 4, 5]

if len(numbers) > 1:

    first_num = numbers.pop(0)   
    numbers.insert(len(numbers), first_num) 

print(numbers)  