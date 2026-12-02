import random
import timeit
from pathlib import Path
from src.lab04.io_txt_csv import write_csv
from src.lab07.search import linear_search, binary_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort


def main() -> None:
    rng = random.Random(42)
    results: list[tuple[str, int, str, str]] = []

    # 1. Бенчмарк сортировок
    sort_algos = [
        ("bubble_sort", bubble_sort),
        ("insertion_sort", insertion_sort),
        ("selection_sort", selection_sort),
        ("sorted", sorted),
    ]

    for n in (1000, 10000, 100000):
        data = [rng.randint(-1_000_000, 1_000_000) for _ in range(n)]
        for name, fn in sort_algos:
            # Квадратичные сортировки на 100 000 элементов работают > 60 секунд
            if n == 100000 and name != "sorted":
                results.append(("sort", n, name, "> 60 s"))
                continue

            repeats = 3 if n <= 10000 else 1
            elapsed = timeit.timeit(lambda: fn(data), number=repeats) / repeats
            results.append(("sort", n, name, f"{elapsed:.6f}"))

    # 2. Бенчмарк поиска (10 000 запросов в списке из 100 000 элементов)
    n_search = 100000
    q_count = 10000
    search_data = [rng.randint(-1_000_000, 1_000_000) for _ in range(n_search)]
    queries = [rng.randint(-1_000_000, 1_000_000) for _ in range(q_count)]

    t_lin = timeit.timeit(lambda: [linear_search(search_data, q) for q in queries], number=1)
    results.append(("search_10k", n_search, "linear_search", f"{t_lin:.6f}"))

    t_sort_once = timeit.timeit(lambda: sorted(search_data), number=1)
    sorted_search_data = sorted(search_data)
    t_bin = timeit.timeit(lambda: [binary_search(sorted_search_data, q) for q in queries], number=1)

    results.append(("search_10k", n_search, "binary_search_only", f"{t_bin:.6f}"))
    results.append(("search_10k", n_search, "sort + binary_search", f"{(t_sort_once + t_bin):.6f}"))

    # 3. Бенчмарк two_sum
    for n in (1000, 10000):
        ts_data = [rng.randint(-100_000, 100_000) for _ in range(n)]
        target = 999_999  # заведомо редкая/отсутствующая сумма для худшего случая

        t_brute = timeit.timeit(lambda: two_sum_brute(ts_data, target), number=1)
        t_fast = timeit.timeit(lambda: two_sum_fast(ts_data, target), number=10) / 10

        results.append(("two_sum", n, "two_sum_brute", f"{t_brute:.6f}"))
        results.append(("two_sum", n, "two_sum_fast", f"{t_fast:.6f}"))

    # Вывод красивой таблицы в консоль
    print(f"{'TASK':<12} | {'N':<8} | {'IMPL':<22} | {'SECONDS':<12}")
    print("-" * 62)
    for task, n, impl, sec in results:
        print(f"{task:<12} | {n:<8} | {impl:<22} | {sec:<12}")

    # Сохранение в data/lab07/bench.csv через write_csv из ЛР4
    out_path = Path("data/lab07/bench.csv")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    write_csv(results, out_path, header=("task", "n", "impl", "seconds"))
    print(f"\nРезультаты сохранены в {out_path}")


if __name__ == "__main__":
    main()
