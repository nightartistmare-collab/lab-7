def calculate_average(numbers):
    if not numbers:
        raise ValueError("Список чисел пуст")

    total = 0
    for number in numbers:
        total = total + number
    return total / len(numbers)


def find_max(numbers):
    maximum = numbers[0]
    for number in numbers:
        maximum = max(maximum, number)
    return maximum


def count_positive(numbers):
    positive_count = 0
    for number in numbers:
        if number > 0:
            positive_count = positive_count + 1
    return positive_count
