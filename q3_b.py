#check whether a string is plindrome or not

s = input("Enter the string:")

if s == s[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")