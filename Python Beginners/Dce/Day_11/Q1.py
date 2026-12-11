def is_palindrome(head: Node, tail: Node) -> bool:
    if not head:
        return True

    left = head
    right = tail

    while left != right and left.prev != right:
        if left.data != right.data:
            return False
        left = left.next
        right = right.prev

    return True
