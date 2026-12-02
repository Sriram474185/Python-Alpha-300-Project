def printReverse(head: ListNode) -> None:
    if head is None:
        return
    printReverse(head.next)
    print(head.val)
