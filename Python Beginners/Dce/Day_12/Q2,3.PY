class DoublyLinkedList:
    def __init__(self):
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: Node) -> None:
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def _add_to_front(self, node: Node) -> None:
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def move_to_front(self, node: Node) -> None:
        self._remove(node)
        self._add_to_front(node)

    def delete_last_node(self) -> Node | None:
        if self.tail.prev == self.head:
            return None  
        last_node = self.tail.prev
        self._remove(last_node)
        return last_node
