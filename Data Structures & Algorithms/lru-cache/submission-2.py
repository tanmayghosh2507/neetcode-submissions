class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None


class LRUCache:

    def __init__(self, capacity: int):
        self.kvmap = defaultdict(Node) # key, val = pointer to the value Node
        self.capacity = capacity
        self.head = None
        self.tail = None
    

    def touch(self, node: Node): # move the node to head
        # no-op if head already
        if node == self.head:
            return
        
        # remove from current position
        if node is self.tail:
            self.evict()
        else:
            node.prev.next = node.next
            node.next.prev = node.prev
        
        # add to head
        self.add_to_head(node)

    
    def evict(self) -> int: # remove the tail node
        temp = self.tail
        self.tail = temp.next
        if temp.next:
            temp.next.prev = None
        return temp.key


    def add_to_head(self, node):
        node.prev = self.head
        self.head.next = node
        self.head = node


    def get(self, key: int) -> int:
        if key not in self.kvmap:
            return -1
        
        node = self.kvmap[key]
        self.touch(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.kvmap:
            node = self.kvmap[key]
            node.val = value
            self.touch(node)
            return
        
        if len(self.kvmap) == self.capacity:
            old_tail_key = self.evict()
            del self.kvmap[old_tail_key]
        
        node = Node(key, value)
        self.kvmap[key] = node
        if self.head is None:
            self.head = node
        else:
            self.add_to_head(node)

        if self.tail is None:
            self.tail = node
