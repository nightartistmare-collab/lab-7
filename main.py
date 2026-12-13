
from calculations import calculate_average, count_positive, find_max


def main():
    numbers = [10, 20, 30]
    average = calculate_average(numbers)
    print("Ожидаемое среднее: 20")
    print("Фактическое среднее:", average)

    negative_numbers = [-10, -5, -20]
    maximum = find_max(negative_numbers)
    print("Ожидаемый максимум: -5")
    print("Фактический максимум:", maximum)

    mixed_numbers = [-1, 0, 1]
    positive_count = count_positive(mixed_numbers)
    print("Ожидаемое количество положительных чисел: 1")
    print("Фактическое количество положительных чисел:", positive_count)


if __name__ == "__main__":
    main()
