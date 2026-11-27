# Count the frequency of each element in a list.

numbers = [3, 1, 6, 6, 7, 1, 2, 10, 5, 3, 2]

frequency = {}

for num in numbers:

    if num in frequency:
        frequency[num] += 1

    else:
        frequency[num] = 1

print(frequency)