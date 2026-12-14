def count_occurrences(lst):
    counted = []

    for num in lst:
        if num not in counted:
            count = 0

            for item in lst:
                if item == num:
                    count += 1

            print(num, "occurs", count, "times")
            counted.append(num)


def main():
    n = int(input("Enter the number of elements: "))
    lst = []

    for i in range(n):
        num = int(input("Enter a number: "))
        lst.append(num)

    count_occurrences(lst)


if __name__ == "__main__":
    main()