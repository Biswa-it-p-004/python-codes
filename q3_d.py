#count vowels and consonants in a string
s = input("Enter the string:")
vowel = 0
consonant = 0
for i in s.lower():
    if i.isalpha():
        if i in 'aeiou':
            vowel += 1
        else:
            consonant += 1
print("vowels:",vowel)
print("consonants",consonant)