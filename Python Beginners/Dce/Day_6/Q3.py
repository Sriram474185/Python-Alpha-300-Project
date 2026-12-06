def removeElements(head: ListNode, val: int) -> ListNode:
    dummy = ListNode(0, head)
    curr = dummy
    while curr.next:
        if curr.next.val == val:
            curr.next = curr.next.next
        else:
            curr = curr.next
            
    return dummy.next
