def addOne(head: ListNode | None) -> ListNode | None:
    sentinel = ListNode(0, head)
    not_nine = sentinel
    curr = head
    while curr:
        if curr.val != 9:
            not_nine = curr
        curr = curr.next
    not_nine.val += 1
    curr = not_nine.next
    while curr:
        curr.val = 0
        curr = curr.next
    return sentinel if sentinel.val == 1 else sentinel.next
