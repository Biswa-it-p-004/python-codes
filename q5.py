def count_vowel_words(s):
    count = 0
    words = s.split()

    for word in words:
        if word[0].lower() in "aeiou":
            count += 1

    return count


def main():
    s = input("Enter a sentence:")
    print("Number of words starting with a vowel:", count_vowel_words(s))


if __name__ == "__main__":
    main()