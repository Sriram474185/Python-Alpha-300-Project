def find_triplets_with_sum(head: Node, tail: Node, target: int) -> list[tuple[int, int, int]]:
    triplets = []
    if not head or not head.next or not head.next.next:
        return triplets

    curr = head
    while curr and curr.next and curr.next != tail:
        left = curr.next
        right = tail
        rem_target = target - curr.data

        while left != right and left.prev != right:
            current_sum = left.data + right.data

            if current_sum == rem_target:
                triplets.append((curr.data, left.data, right.data))
                left = left.next
                right = right.prev
            elif current_sum < rem_target:
                left = left.next
            else:
                right = right.prev

        curr = curr.next

    return triplets

