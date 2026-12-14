s =input("Enter a string:")
n =len(s)

if n % 2 == 0:
    first = s[:n//2]
    second = s[n//2:]

else:
    first = s[:n//2]
    second = s[n//2+1:]

if first == second:
    print("Symmetric")
else:
    print("Asymmentric")