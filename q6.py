def convert_sentence(s):
    result = ""
    new_word = True

    for ch in s:
        if ch == " ":
            result += ch
            new_word = True
        else:
            if new_word:
                if 'a' <= ch <= 'z':
                    result += chr(ord(ch) - 32)
                else:
                    result += ch
                new_word = False
            else:
                if 'A' <= ch <= 'Z':
                    result += chr(ord(ch) + 32)
                else:
                    result += ch

    return result


def main():
    s = input("Enter a sentence: ")
    print(convert_sentence(s))


if __name__ == "__main__":
    main()