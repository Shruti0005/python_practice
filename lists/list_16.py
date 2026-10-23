# Calculate the average of all numbers in a list.

numbers = [3, 2, 1, 6, 5, 9, 8]

total_num = 0
avg_num = 0

for num in numbers:
    total_num += num

avg_num = total_num / len(numbers)

print(f"The average of the list is {avg_num}.")