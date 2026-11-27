# Separate the negative and positive numbers into two different lists.

numbers = [3, 1, -4, 0, 4, -11, 10, 2, 5, -9]

positve_num = []
negative_num = []

for num in numbers:
    
    if num > 0:
        positve_num.append(num)
    
    if num < 0:
        negative_num.append(num)

print(f"Positive numbers: {positve_num}")
print(f"Negative numbers: {negative_num}")