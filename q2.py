def replace_repeated(s):
    result = ""

    for i in range(len(s)):
        if i > 0 and s[i] == s[i - 1]:
            result += "*"
        else:
            result += s[i]

    return result


def main():
    s = input("Enter a string: ")
    print(replace_repeated(s))


if __name__ == "__main__":
    main()