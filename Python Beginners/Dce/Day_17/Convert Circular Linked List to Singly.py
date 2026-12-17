def circular_to_singly(head: ListNode) -> ListNode:
    if not head:
        return None
    
    curr = head
    while curr.next != head:
        curr = curr.next
        
    curr.next = None
    return head
