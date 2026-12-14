def count_words(s):
    words = s.split()
    return len(words)


def main():
    s = input("Enter a string: ")
    print("Number of words:", count_words(s))


if __name__ == "__main__":
    main()