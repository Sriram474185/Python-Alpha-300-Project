class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def rotateDLL(head, k):
    if head is None or head.next is None:
        return head

    tail = head
    n = 1

    while tail.next:
        tail = tail.next
        n += 1

    k = k % n

    if k == 0:
        return head

    tail.next = head
    head.prev = tail

    new_tail = head
    for _ in range(n - k - 1):
        new_tail = new_tail.next

    new_head = new_tail.next
    new_tail.next = None
    new_head.prev = None

    return new_head
