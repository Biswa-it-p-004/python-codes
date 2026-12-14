def common_elements(list1, list2):
    result = []

    for item in list1:
        if item in list2 and item not in result:
            result.append(item)

    return result


def main():
    n1 = int(input("Enter the number of elements in first list: "))
    list1 = []

    for i in range(n1):
        num = int(input("Enter a number: "))
        list1.append(num)

    n2 = int(input("Enter the number of elements in second list: "))
    list2 = []

    for i in range(n2):
        num = int(input("Enter a number: "))
        list2.append(num)

    print("Common elements:", common_elements(list1, list2))


if __name__ == "__main__":
    main()