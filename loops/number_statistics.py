# Create a program that keeps asking for numbers until 0 is entered and then prints:
# total numbers entered
# sum
# average
# largest number
# smallest number

count_num = 0
total_num = 0
largest = None
smallest = None

while True:
    number = int(input("Enter number: "))

    if number == 0:
        break

    if number < 0:
        print("Negative numbers are not allowed. Try again.")
        continue

    count_num += 1
    total_num += number

    if largest is None or number > largest:
        largest = number

    if smallest is None or number < smallest:
        smallest = number

if count_num > 0:
    average_num = total_num / count_num

    print(f"Total counts of numbers: {count_num}")
    print(f"Summation of numbers: {total_num}")
    print(f"Average: {average_num}")
    print(f"Largest number: {largest}")
    print(f"Smallest number: {smallest}")

else:
    print("No positive numbers were entered.")