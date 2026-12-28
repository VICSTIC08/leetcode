"""
146. LRU Cache | Medium | Linked List
Pattern: dict {key: node} for O(1) lookup + doubly linked list for O(1) reordering (LRU at left, MRU at right)
Key: dummy left/right nodes; get = move node to MRU end; put = replace/insert at MRU, then evict left.next if over capacity
Time O(1) per get/put, Space O(capacity)
Watch: node stores its own key (needed to del from the dict on eviction); dummies aren't in the dict
"""


class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}  # key -> Node
        self.left = Node(0, 0)  # dummy, LRU side
        self.right = Node(0, 0)  # dummy, MRU side
        self.left.next = self.right
        self.right.prev = self.left

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def insert(self, node):  # add just before right (most recent)
        prev = self.right.prev
        prev.next = node
        self.right.prev = node
        node.next = self.right
        node.prev = prev

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        node = Node(key, value)
        self.cache[key] = node
        self.insert(node)

        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]  # drop it from the dict too
