# Find the elements that appear in the first list but not the second.

num_1 = [2, 6, 7, 1, 9]
num_2 = [1, 7, 5, 8, 10, 2]

result = []

for n in num_1:

    if n not in num_2:
        result.append(n)
        
print(result)