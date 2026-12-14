def remove_duplicates(lst):
    result = []

    for item in lst:
        if item not in result:
            result.append(item)

    return result


def main():
    n = int(input("Enter the number of elements: "))
    lst = []

    for i in range(n):
        value = int(input("Enter a value: "))
        lst.append(value)

    print("List without duplicates:", remove_duplicates(lst))


if __name__ == "__main__":
    main()