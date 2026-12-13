def calculate_average(numbers):
    if not numbers:
        raise ValueError("Список чисел пуст")

    return sum(numbers) / len(numbers)


def find_max(numbers):
    maximum = numbers[0]
    for number in numbers:
        maximum = max(maximum, number)
    return maximum


def count_positive(numbers):
    return sum(1 for number in numbers if number > 0)
