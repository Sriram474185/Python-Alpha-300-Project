    def add_at_tail(self, val: int) -> None:
        new_node = Node(val)
        last_node = self.tail.prev
        new_node.prev = last_node
        new_node.next = self.tail
        last_node.next = new_node
        self.tail.prev = new_node

        self.size += 1
