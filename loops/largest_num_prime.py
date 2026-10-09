# Find the largest prime number between 1 and 100.

largest_prime_num = 0

for i in range(1, 100):

    is_prime = True

    if i < 2:
        is_prime = False

    for j in range(2, i):
        if i % j == 0:
            is_prime = False
            break

    if is_prime and i > largest_prime_num:
        largest_prime_num = i

print(f"Largest prime number is {largest_prime_num}")