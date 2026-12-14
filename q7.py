def reverse_words(s):
    words = s.split()
    result = []

    for word in words:
        result.append(word[::-1])

    return " ".join(result)


def main():
    s = input("Enter a sentence: ")
    print(reverse_words(s))


if __name__ == "__main__":
    main()