def remove_duplicates(s):
    result = ""

    for ch in s:
        if ch not in result:
            result += ch

    return result


def main():
    s = input("Enter a string: ")
    print("String after removing repeated characters:", remove_duplicates(s))


if __name__ == "__main__":
    main()