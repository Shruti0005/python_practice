# Find the sum of all prime numbers between 1 and 100.

total_num = 0

for i in range(1, 101):

    is_prime = True    

    if i < 2:
        is_prime = False

    for j in range(2, i):

        if i % j == 0:
            is_prime = False
            break

    if is_prime:
        total_num += i

print(total_num)