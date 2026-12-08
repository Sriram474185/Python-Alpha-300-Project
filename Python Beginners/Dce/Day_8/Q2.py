    def add_at_head(self, val: int) -> None:
        new_node = Node(val)
        first_node = self.head.next
        new_node.prev = self.head
        new_node.next = first_node
        first_node.prev = new_node
        self.head.next = new_node

        self.size += 1
