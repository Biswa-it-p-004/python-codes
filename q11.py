def reverse_list(numbers):
    reversed_list = []

    for i in range(len(numbers) - 1, -1, -1):
        reversed_list.append(numbers[i])

    return reversed_list


def main():
    n = int(input("Enter the number of elements: "))
    numbers = []

    for i in range(n):
        num = int(input("Enter a number: "))
        numbers.append(num)

    result = reverse_list(numbers)
    print("Reversed list:", result)


if __name__ == "__main__":
    main()