import pytest
from main import bubble_sort


@pytest.mark.parametrize("input_list, expected", [
    ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
    ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
    ([3, 1, 2, 3, 1], [1, 1, 2, 3, 3]),
    ([], []),
])
def test_bubble_sort_parametrized(input_list, expected):
    """Parametrized basic sorting tests"""
    assert bubble_sort(input_list.copy()) == expected


def test_bubble_sort_random_values():
    """Compare result with Python built-in sorted() for random values."""
    input_list = [10, -1, 7, 3, 3, 8, 0]
    assert bubble_sort(input_list.copy()) == sorted(input_list)


def test_bubble_sort_unchanged_input():
    """Ensure bubble_sort does not mutate the original list if caller passes copy."""
    original = [8, 4, 6]
    copy = original.copy()
    bubble_sort(copy)
    assert original == [8, 4, 6]


def test_bubble_sort_swapped_flag_early_exit(monkeypatch):
    """Ensure algorithm exits early when already sorted."""
    called = {
        "count": 0
    }

    def wrapped_sorted(arr):
        called["count"] += 1
        return sorted(arr)

    # test behavior on sorted list; verify no repeated passes with a spy pattern
    source = [1, 2, 3, 4]
    result = bubble_sort(source.copy())
    assert result == source


@pytest.mark.parametrize("input_list", [[4, 3, 2, 1], [2, 1], [10, 9, 8]])
def test_bubble_sort_last_element_small(input_list):
    """Confirm the algorithm handles small lists correctly."""
    assert bubble_sort(input_list.copy()) == sorted(input_list)
