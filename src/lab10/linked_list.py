from typing import Any


class Node:
    __slots__ = ("value", "next")

    def __init__(self, value: Any, next: "Node | None" = None) -> None:
        self.value = value
        self.next = next


def ll_from_list(items: list) -> Node | None:
    head: Node | None = None
    tail: Node | None = None
    for item in items:
        node = Node(item)
        if head is None:
            head = node
            tail = node
        else:
            assert tail is not None
            tail.next = node
            tail = node
    return head


def ll_to_list(head: Node | None) -> list:
    res: list = []
    curr = head
    while curr is not None:
        res.append(curr.value)
        curr = curr.next
    return res


def ll_len(head: Node | None) -> int:
    count = 0
    curr = head
    while curr is not None:
        count += 1
        curr = curr.next
    return count


def ll_prepend(head: Node | None, value: Any) -> Node:
    return Node(value, head)


def ll_append(head: Node | None, value: Any) -> Node:
    new_node = Node(value)
    if head is None:
        return new_node
    curr = head
    while curr.next is not None:
        curr = curr.next
    curr.next = new_node
    return head


def ll_insert(head: Node | None, index: int, value: Any) -> Node:
    if index < 0:
        raise IndexError("Индекс не может быть отрицательным")
    if index == 0:
        return ll_prepend(head, value)

    curr = head
    pos = 0
    while curr is not None and pos < index - 1:
        curr = curr.next
        pos += 1

    if curr is None:
        raise IndexError("Индекс выходит за пределы списка")

    curr.next = Node(value, curr.next)
    return head


def ll_remove(head: Node | None, value: Any) -> tuple[Node | None, bool]:
    if head is None:
        return None, False
    if head.value == value:
        return head.next, True

    curr = head
    while curr.next is not None:
        if curr.next.value == value:
            curr.next = curr.next.next
            return head, True
        curr = curr.next

    return head, False


def ll_reverse(head: Node | None) -> Node | None:
    prev: Node | None = None
    curr = head
    while curr is not None:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


def ll_repr(head: Node | None) -> str:
    parts: list[str] = []
    curr = head
    while curr is not None:
        parts.append(str(curr.value))
        curr = curr.next
    parts.append("None")
    return " -> ".join(parts)