def insert_at_position(head, pos, data):
    if pos < 0:
        return head

    new_node = Node(data)
    if pos == 0:
        new_node.next = head
        if head:
            head.prev = new_node
        return new_node
    curr = head
    for _ in range(pos - 1):
        if not curr:
            return head  #
        curr = curr.next

    if not curr:
        return head  
    new_node.next = curr.next
    new_node.prev = curr

    if curr.next:
        curr.next.prev = new_node
    curr.next = new_node

    return head
