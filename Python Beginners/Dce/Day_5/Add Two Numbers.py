def addTwoNumbers(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    head = l1
    prev = None
    carry = 0

    while l1 or l2:
        val1 = l1.val if l1 else 0
        val2 = l2.val if l2 else 0
        
        carry, digit = divmod(val1 + val2 + carry, 10)

        if l1:
            l1.val = digit
            prev = l1
            l1 = l1.next
        else:
            prev.next = l2
            l2.val = digit
            prev = l2

        if l2:
            l2 = l2.next
    if carry:
        prev.next = ListNode(carry)

    return head
