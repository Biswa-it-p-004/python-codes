#count the frequency of each character in a string
s = input("Enter a string: ")

for ch in s:
    if s.index(ch) == s.rindex(ch) or ch == s[s.index(ch)]:
        print(ch, ":", s.count(ch))