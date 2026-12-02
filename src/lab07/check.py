import random
from src.lab07.search import linear_search, binary_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort


def check_sorting() -> None:
    rng = random.Random(42)
    edge_cases = [[], [1], [2, 1], [1, 2, 3], [3, 2, 1], [5, 5, 5, 5]]

    for case in edge_cases:
        expected = sorted(case)
        for fn in (bubble_sort, insertion_sort, selection_sort):
            orig = list(case)
            res = fn(orig)
            assert res == expected, f"{fn.__name__} failed on {case}"
            assert orig == case, f"{fn.__name__} mutated input list"

    for _ in range(100):
        n = rng.randint(0, 50)
        data = [rng.randint(-100, 100) for _ in range(n)]
        expected = sorted(data)
        for fn in (bubble_sort, insertion_sort, selection_sort):
            orig = list(data)
            assert fn(orig) == expected
            assert orig == data


def check_search() -> None:
    rng = random.Random(42)

    assert linear_search([], 5) == -1
    assert binary_search([], 5) == -1

    for _ in range(100):
        n = rng.randint(1, 50)
        data = [rng.randint(-50, 50) for _ in range(n)]
        target = rng.randint(-60, 60)

        expected_lin = data.index(target) if target in data else -1
        assert linear_search(data, target) == expected_lin

        sorted_data = sorted(data)
        idx_bin = binary_search(sorted_data, target)
        if target in sorted_data:
            assert 0 <= idx_bin < len(sorted_data) and sorted_data[idx_bin] == target
        else:
            assert idx_bin == -1


def check_two_sum() -> None:
    rng = random.Random(42)

    assert two_sum_brute([], 10) is None
    assert two_sum_fast([], 10) is None
    assert two_sum_brute([5], 10) is None
    assert two_sum_fast([5], 10) is None

    for _ in range(100):
        n = rng.randint(2, 40)
        data = [rng.randint(-30, 30) for _ in range(n)]
        target = rng.randint(-60, 60)

        res_brute = two_sum_brute(data, target)
        res_fast = two_sum_fast(data, target)

        if res_brute is None:
            assert res_fast is None
        else:
            assert res_fast is not None
            i, j = res_fast
            assert 0 <= i < j < len(data)
            assert data[i] + data[j] == target


def main() -> None:
    check_sorting()
    check_search()
    check_two_sum()
    print("OK")


if __name__ == "__main__":
    main()
