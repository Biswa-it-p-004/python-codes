def calculate(numbers):
    total = 0

    for num in numbers:
        total += num

    average = total / len(numbers)
    return total, average


def main():
    n = int(input("Enter the number of elements: "))
    numbers = []

    for i in range(n):
        num = float(input("Enter a number: "))
        numbers.append(num)

    total, average = calculate(numbers)

    print("Sum =", total)
    print("Average =", average)


if __name__ == "__main__":
    main()