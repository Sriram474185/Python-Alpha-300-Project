def delete_node_by_pointer(node):
    if not node:
        return None

    new_head = node.next if node.prev is None else None

    if node.prev:
        node.prev.next = node.next

    if node.next:
        node.next.prev = node.prev

    node.prev = None
    node.next = None

    return new_head
