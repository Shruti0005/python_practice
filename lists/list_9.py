# Create a list of numbers and reverse it without using slicing or reverse().

numbers = [10, 20, 30, 40, 50, 60]

reverse_list = []
list_length = len(numbers)

for i in range(list_length -1, -1, -1):
    reverse_list.append(numbers[i])

print(reverse_list)