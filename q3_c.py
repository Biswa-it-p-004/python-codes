#delete the ith character from a string
s = input("Enter the string:")
i = int(input("Enter the index to delete:"))

if 0<= i < len(s):
    s = s[:i] + s[i+1:]
    print(s)

else:
    print("Ivalid Index")