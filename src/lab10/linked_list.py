from typing import Any


class Node:
    __slots__ = ("value", "next") #экономит память(не создается внутренний словарь __dict__ у каждого узла)
#хранит значение value и ссылку на след next
    def __init__(self, value: Any, next: "Node | None" = None) -> None:
        self.value = value
        self.next = next


def ll_from_list(items: list) -> Node | None: #питоновский список в цепочку узлов, держим 2 указателя:
    head: Node | None = None #на 1й узел
    tail: Node | None = None #на последний
    for item in items:
        node = Node(item)
        if head is None:
            head = node
            tail = node #сдвигаем, строим список за O(n)
        else:
            assert tail is not None
            tail.next = node
            tail = node
    return head


def ll_to_list(head: Node | None) -> list: #проходит по цепочке узлов(head->None) и собирает значения в список
    res: list = []
    curr = head
    while curr is not None: #добавляем curr.value в обычный список
        res.append(curr.value)
        curr = curr.next #шагаем
    return res


def ll_len(head: Node | None) -> int: #такой же проход со счетчиком(сколько всего узлов в цепочке), O(n)
    count = 0
    curr = head
    while curr is not None:
        count += 1
        curr = curr.next
    return count


def ll_prepend(head: Node | None, value: Any) -> Node: 
    return Node(value, head) #создает новый узел(ссыл. на старую голову) в начало перед стар.гол., возвращает новый первый узел за O(1)


def ll_append(head: Node | None, value: Any) -> Node:
    new_node = Node(value)
    if head is None:
        return new_node
    curr = head
    while curr.next is not None: #доходим до последнего узла
        curr = curr.next
    curr.next = new_node #цепляем нов.уз. в хвост, O(n)
    return head


def ll_insert(head: Node | None, index: int, value: Any) -> Node: #нагает от начала, вклинивает нов.уз. в середниу списка, куда надо, O(n)
    if index < 0:
        raise IndexError("Индекс не может быть отрицательным")
    if index == 0:
        return ll_prepend(head, value)

    curr = head
    pos = 0
    while curr is not None and pos < index - 1: #шагаем до узла, после надо вставить новый
        curr = curr.next
        pos += 1

    if curr is None:
        raise IndexError("Индекс выходит за пределы списка")

    curr.next = Node(value, curr.next)
    return head


def ll_remove(head: Node | None, value: Any) -> tuple[Node | None, bool]:
    if head is None:
        return None, False
    if head.value == value: #если удаляем 1й узел
        return head.next, True

    curr = head
    while curr.next is not None:
        if curr.next.value == value: #ищем узел перед удаляемым
            curr.next = curr.next.next #перепрыгиваем его(перекидываем ссылку пред. узла через него)
            return head, True
        curr = curr.next

    return head, False 
#новая голова, True/False


def ll_reverse(head: Node | None) -> Node | None: #разворот без новых узлов
    prev: Node | None = None
    curr = head
    while curr is not None:
        nxt = curr.next #запоминаем след узел
        curr.next = prev #разворачиваем стрелку текущего узла назад
        prev = curr #сдвигаем prev на текущий узел
        curr = nxt #переход к сохраненному след узлу
    return prev #prep стал новой головой развернутого списка


def ll_repr(head: Node | None) -> str: #собирает значения всех узлов в строки(превращает цепочку узлов в красивую строку для вывода через print)
    parts: list[str] = []
    curr = head
    while curr is not None:
        parts.append(str(curr.value))
        curr = curr.next
    parts.append("None") #добавляет None в конец
    return " -> ".join(parts) #склеивает