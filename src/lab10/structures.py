from collections import deque
from typing import Any



def stack_push(st: list, item: Any) -> None:
    st.append(item)


def stack_pop(st: list) -> Any:
    if not st:
        raise IndexError("Невозможно извлечь элемент: стек пуст")
    return st.pop()


def stack_peek(st: list) -> Any:
    if not st:
        return None
    return st[-1]


def stack_is_empty(st: list) -> bool:
    return len(st) == 0



def queue_enqueue(q: deque, item: Any) -> None:
    q.append(item)


def queue_dequeue(q: deque) -> Any:
    if not q:
        raise IndexError("Невозможно извлечь элемент: очередь пуста")
    return q.popleft()


def queue_peek(q: deque) -> Any:
    if not q:
        return None
    return q[0]


def queue_is_empty(q: deque) -> bool:
    return len(q) == 0



def is_balanced(s: str) -> bool:
    st: list[str] = []
    pairs = {")": "(", "]": "[", "}": "{"}
    openers = set(pairs.values())

    for ch in s:
        if ch in openers:
            stack_push(st, ch)
        elif ch in pairs:
            if stack_is_empty(st) or stack_pop(st) != pairs[ch]:
                return False

    return stack_is_empty(st)