#reverse a string without reversing the words
s = input("Enter a string: ")
words = s.split()
words.reverse()

print(" ".join(words))