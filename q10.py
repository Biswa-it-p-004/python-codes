def find_largest_smallest(numbers):
    largest = numbers[0]
    smallest = numbers[0]

    for num in numbers:
        if num > largest:
            largest = num

        if num < smallest:
            smallest = num

    return largest, smallest


def main():
    n = int(input("Enter the number of elements: "))
    numbers = []

    for i in range(n):
        num = int(input("Enter a number: "))
        numbers.append(num)

    largest, smallest = find_largest_smallest(numbers)

    print("Largest number =", largest)
    print("Smallest number =", smallest)


if __name__ == "__main__":
    main()