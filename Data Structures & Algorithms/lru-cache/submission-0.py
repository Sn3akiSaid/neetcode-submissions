class Node:
    def __init__(self, key, val) -> None:
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:


    def __init__(self, capacity: int):
        self.cache = {} # Map key to nodes
        self.capacity = capacity

        # Dummy nodes that tell us the least/most recently used values
        self.left, self.right = Node(0, 0), Node(0, 0)
        # Doubly link the nodes
        self.left.next, self.right.prev = self.right, self.left

    def remove(self, node):
        """ Remove node from list """
        prv, nxt = node.prev, node.next
        prv.next, nxt.prev = nxt, prv


    def insert(self, node):
        """ Insert node at right """
        prv, nxt = self.right.prev, self.right
        prv.next = nxt.prev = node
        node.next, node.prev = nxt, prv


    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        if self.capacity < len(self.cache):
            # remove from the list and delete the LRU node from the cache
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]