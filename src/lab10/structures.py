from collections import deque
from typing import Any


#стек (LIFO)

def stack_push(st: list, item: Any) -> None: #list - операции с прав. конца за O(1)
    st.append(item) # кладет эл-т в конец списка(на вершину стека), O(1)


def stack_pop(st: list) -> Any:
    if not st:
        raise IndexError("Невозможно извлечь элемент: стек пуст")
    return st.pop() #снимает послед. эл-т, O(1)


def stack_peek(st: list) -> Any:
    if not st:
        return None
    return st[-1] #возврат послед. эл-та без удал-я, None, если список пуст


def stack_is_empty(st: list) -> bool:
    return len(st) == 0


#очередь(FIFO)

def queue_enqueue(q: deque, item: Any) -> None:
    q.append(item) #добавляет в правый конец(хвост оч-ди), O(1)

def queue_dequeue(q: deque) -> Any:
    if not q:
        raise IndexError("Невозможно извлечь элемент: очередь пуста")
    return q.popleft() #забирает 1й эл-т слева, O(1)


def queue_peek(q: deque) -> Any:
    if not q:
        return None
    return q[0] #возвращает 1й эл-т без удаления или None


def queue_is_empty(q: deque) -> bool:
    return len(q) == 0


#проверка скобок
def is_balanced(s: str) -> bool:
    st: list[str] = [] #создаем пустой стек, словарь соответствий закрывающая-открывающая и множество открывающих скобок
    pairs = {")": "(", "]": "[", "}": "{"} #словарь соответствий
    openers = set(pairs.values()) #множ-во открыв-х скобок, для проверки, что тек. символ - открыв-я скобка

    for ch in s: #открыв. скобку кладем в стек
        if ch in openers: 
            stack_push(st, ch) #при встрече закрыв. достаем верхнюю из стека
        elif ch in pairs:
            if stack_is_empty(st) or stack_pop(st) != pairs[ch]: #стек пуст или скобки не совпали
                return False

    return stack_is_empty(st) #в конце стек должен быть пустым, иначе остались незакрытые скобки