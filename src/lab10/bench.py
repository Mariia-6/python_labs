from collections import deque
import timeit
from pathlib import Path
from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend
from src.lab10.structures import (
    queue_dequeue,
    queue_enqueue,
    stack_pop,
    stack_push,
)


def bench_queue_deque(n: int) -> None:
    q: deque[int] = deque()
    for i in range(n):
        queue_enqueue(q, i)
    for _ in range(n):
        queue_dequeue(q)


def bench_queue_list(n: int) -> None:
    q: list[int] = []
    for i in range(n):
        q.append(i)
    for _ in range(n):
        q.pop(0)


def bench_stack(n: int) -> None:
    st: list[int] = []
    for i in range(n):
        stack_push(st, i)
    for _ in range(n):
        stack_pop(st)


def bench_prepend_ll(n: int) -> None:
    head = None
    for i in range(n):
        head = ll_prepend(head, i)


def bench_prepend_list(n: int) -> None:
    lst: list[int] = []
    for i in range(n):
        lst.insert(0, i)


def main() -> None:
    results: list[tuple[str, int, str, str]] = []

    for n in (10_000, 100_000):
        repeats = 5 if n == 10_000 else 1

        t_q_deq = timeit.timeit(lambda: bench_queue_deque(n), number=repeats) / repeats
        t_q_lst = timeit.timeit(lambda: bench_queue_list(n), number=repeats) / repeats
        results.append(("queue_fifo", n, "deque (popleft)", f"{t_q_deq:.6f}"))
        results.append(("queue_fifo", n, "list (pop(0))", f"{t_q_lst:.6f}"))

        t_st = timeit.timeit(lambda: bench_stack(n), number=repeats) / repeats
        results.append(("stack_lifo", n, "list (append/pop)", f"{t_st:.6f}"))

        t_ll = timeit.timeit(lambda: bench_prepend_ll(n), number=repeats) / repeats
        t_ins = timeit.timeit(lambda: bench_prepend_list(n), number=repeats) / repeats
        results.append(("prepend", n, "linked_list (ll_prepend)", f"{t_ll:.6f}"))
        results.append(("prepend", n, "list (insert(0, x))", f"{t_ins:.6f}"))

    print(f"{'TASK':<14} | {'N':<8} | {'IMPL':<26} | {'SECONDS':<12}")
    print("-" * 68)
    for task, n, impl, sec in results:
        print(f"{task:<14} | {n:<8} | {impl:<26} | {sec:<12}")

    out_path = Path("data/lab10/bench.csv")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    write_csv(results, out_path, header=("task", "n", "impl", "seconds"))
    print(f"\nРезультаты сохранены в {out_path}")


if __name__ == "__main__":
    main()