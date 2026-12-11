def find_pairs_with_sum(head: Node, tail: Node, target: int) -> list[tuple[int, int]]:
    pairs = []
    if not head or head == tail:
        return pairs

    left = head
    right = tail

    while left != right and left.prev != right:
        current_sum = left.data + right.data

        if current_sum == target:
            pairs.append((left.data, right.data))
            left = left.next
            right = right.prev
        elif current_sum < target:
            left = left.next
        else:
            right = right.prev

    return pairs

