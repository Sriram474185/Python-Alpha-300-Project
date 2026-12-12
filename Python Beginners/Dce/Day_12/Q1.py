class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}  
        self.dll = DoublyLinkedList()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.dll.move_to_front(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.dll.move_to_front(node)
        else:
            if len(self.cache) >= self.capacity:
                lru_node = self.dll.delete_last_node()
                if lru_node:
                    del self.cache[lru_node.key]
            
            new_node = Node(key, value)
            self.cache[key] = new_node
            self.dll._add_to_front(new_node)
