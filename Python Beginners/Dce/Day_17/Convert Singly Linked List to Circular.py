def singly_to_circular(head: ListNode) -> ListNode:
    if not head:
        return None
    
    curr = head
    while curr.next:
        curr = curr.next
        
    curr.next = head
    return head
