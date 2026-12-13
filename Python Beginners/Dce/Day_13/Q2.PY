
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
        self.random = None


def cloneDLL(head):
    if head is None:
        return None

    curr = head

    while curr:
        clone = Node(curr.data)

        clone.next = curr.next
        clone.prev = curr

        if curr.next:
            curr.next.prev = clone

        curr.next = clone

        curr = clone.next
    curr = head

    while curr:
        clone = curr.next

        if curr.random:
            clone.random = curr.random.next

        curr = clone.next

    curr = head
    clone_head = head.next

    while curr:
        clone = curr.next
        original_next = clone.next

        curr.next = original_next

        if original_next:
            original_next.prev = curr

        if original_next:
            clone.next = original_next.next
            if clone.next:
                clone.next.prev = clone

        curr = original_next

    return clone_head
