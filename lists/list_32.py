# Check whether a list is a palindrome.

numbers = [1, 2, 3, 2, 1]
reverse_num = numbers[::-1]

if numbers == reverse_num:
    print(f"List is Palindrome.")

else:
    print(f"List is not Palindrome.")