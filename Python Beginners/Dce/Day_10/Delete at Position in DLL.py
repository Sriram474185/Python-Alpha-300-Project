def delete_at_position(head, pos):
    if not head or pos < 0:
        return head

    curr = head
    for _ in range(pos):
        if not curr:
            return head  
        curr = curr.next

    if not curr:
        return head  

    if curr == head:
        head = curr.next

    if curr.next:
        curr.next.prev = curr.prev

    if curr.prev:
        curr.prev.next = curr.next

    curr.prev = None
    curr.next = None

    return head
