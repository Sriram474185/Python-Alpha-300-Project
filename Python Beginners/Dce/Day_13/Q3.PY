
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


def reverseInGroups(head, k):
    if head is None or k <= 1:
        return head

    curr = head
    new_head = None
    count = 0

    while curr and count < k:
        next_node = curr.next

        curr.next = curr.prev
        curr.prev = next_node

        new_head = curr
        curr = next_node

        count += 1

    if curr:
        next_group_head = reverseInGroups(curr, k)

        head.next = next_group_head
        next_group_head.prev = head

    return new_head
