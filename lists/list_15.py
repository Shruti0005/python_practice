# Count positive, negative, and zero values in a list.

numbers = [1, 3, -2, 11, 0, 8, -1, 3, -2]

positive_count = 0
negative_count = 0
zero_count = 0

for num in numbers:

    if num == 0:
        zero_count += 1

    elif num > 0:
        positive_count += 1

    else:
        negative_count += 1

print(f"Positive number count: {positive_count}")
print(f"Negative number count: {negative_count}")
print(f"Zero number count: {zero_count}")