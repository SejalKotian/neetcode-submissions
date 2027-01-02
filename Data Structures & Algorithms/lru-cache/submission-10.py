

class DoubleNode:
    def __init__(self, key:int, val: int, prev=None, next=None):
        self.key=key #for hashmap lookup
        self.val=val
        self.prev=prev
        self.next=next

class LRUCache:

    def __init__(self, capacity: int):
        #hashmap for lookup o(1)
        #doubly linked list for node removal and insertion
        #maintain head and tail
        self.head=None
        self.tail=None
        self.hashmap={}
        self.capacity=capacity 
        
    def insert_at_end(self, node):
        node.next=None
        if not self.head:
            self.head=node
            self.tail=node
            node.prev=None
            return node
        self.tail.next=node
        node.prev=self.tail
        self.tail=node

    def remove_node(self, node):
        if not self.head:
            return 
            
        left= node.prev
        right=node.next

        if left and right:
            left.next=right
            right.prev=left
        elif not left and not right:
            self.head=None
            self.tail=None 
        elif not left:
            self.head=right
            right.prev=None
        elif not right:
            left.next=None
            self.tail=left

        node.prev=None
        node.next=None

    def get(self, key: int) -> int:
        #lookup key in hashmap
        #and then search that key in linked list and put it at the front
        #remove from its position and insert at beginning

        if key in self.hashmap:
            node= self.hashmap[key]
            self.remove_node(node)
            self.insert_at_end(node)
            return node.val
        else:
            return -1

    def put(self, key: int, value: int) -> None:

        
        if key not in self.hashmap:
            new_node = DoubleNode(key, value)
            self.hashmap[key]=new_node
            self.insert_at_end(new_node)
        else:
            org_node = self.hashmap[key]
            self.remove_node(org_node)
            new_node = DoubleNode(key, value)
            self.hashmap[key] = new_node  
            self.insert_at_end(new_node)

        if len(self.hashmap)>self.capacity:
            lru_node=self.head
            self.remove_node(lru_node)

            del self.hashmap[lru_node.key]

