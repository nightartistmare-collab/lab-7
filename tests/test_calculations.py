
import pytest

from calculations import calculate_average, count_positive, find_max


def test_average_positive_numbers():
    assert calculate_average([10, 20, 30]) == 20


def test_average_mixed_numbers():
    assert calculate_average([-2, 0, 5]) == 1


def test_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])


def test_max_negative_numbers():
    assert find_max([-10, -5, -20]) == -5


def test_max_repeated_numbers():
    assert find_max([3, 7, 7, 2]) == 7


def test_count_positive_with_zero():
    assert count_positive([-1, 0, 1]) == 1


def test_count_positive_multiple_numbers():
    assert count_positive([2, -3, 4, 0, 5]) == 3
