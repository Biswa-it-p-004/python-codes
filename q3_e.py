#check whether a string contains at least one digit and one alphabet
s = input("Enter the string:")
digit = False
alphabet = False
for ch in s:
    if ch.isdigit():
        digit = True
    if ch.isalpha():
        alphabet = True
if digit and alphabet:
    print("contains both digit and alphabets")
else:
    print("contains either digit or alphabets but do not contain both")