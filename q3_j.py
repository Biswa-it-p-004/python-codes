#count the number of common characters in a pair of strings
s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

common = set(s1) & set(s2)

print("Common characters:", common)
print("Number of common characters:", len(common))