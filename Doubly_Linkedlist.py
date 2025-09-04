# author: TrangTruong

class DoublyLinkedList:
    class Node:
        def __init__(self, data, prev=None, next=None):
            self.data = data
            self.prev = prev
            self.next = next

        def __str__(self):
            return str(self.data)

    def __init__(self):
        self.size = 0
        self.head = None
        self.tail = None

    # Empty the linked list, O(n)
    def clear(self):
        trav = self.head
        while trav:
            next_node = trav.next
            trav.prev = trav.next = None
            trav.data = None
            trav = next_node
        self.head = self.tail = None
        self.size = 0

    # Return the size of this linked list
    def __len__(self):
        return self.size

    # Is this linked list empty?
    def is_empty(self):
        return self.size == 0

    # Add an element to the tail
    def add(self, elem):
        self.add_last(elem)

    # Add a node to the tail, O(1)
    def add_last(self, elem):
        if self.is_empty():
            self.head = self.tail = self.Node(elem)
        else:
            self.tail.next = self.Node(elem, self.tail, None)
            self.tail = self.tail.next
        self.size += 1

    # Add an element to the beginning, O(1)
    def add_first(self, elem):
        if self.is_empty():
            self.head = self.tail = self.Node(elem)
        else:
            self.head.prev = self.Node(elem, None, self.head)
            self.head = self.head.prev
        self.size += 1

    # Peek first element, O(1)
    def peek_first(self):
        if self.is_empty():
            raise RuntimeError("Empty list")
        return self.head.data

    # Peek last element, O(1)
    def peek_last(self):
        if self.is_empty():
            raise RuntimeError("Empty list")
        return self.tail.data

    # Remove first, O(1)
    def remove_first(self):
        if self.is_empty():
            raise RuntimeError("Empty list")
        data = self.head.data
        self.head = self.head.next
        self.size -= 1
        if self.is_empty():
            self.tail = None
        else:
            self.head.prev = None
        return data

    # Remove last, O(1)
    def remove_last(self):
        if self.is_empty():
            raise RuntimeError("Empty list")
        data = self.tail.data
        self.tail = self.tail.prev
        self.size -= 1
        if self.is_empty():
            self.head = None
        else:
            self.tail.next = None
        return data

    # Internal remove node, O(1)
    def _remove(self, node):
        if node.prev is None:
            return self.remove_first()
        if node.next is None:
            return self.remove_last()

        node.next.prev = node.prev
        node.prev.next = node.next
        data = node.data
        node.prev = node.next = node.data = None
        self.size -= 1
        return data

    # Remove at index, O(n)
    def remove_at(self, index):
        if index < 0 or index >= self.size:
            raise ValueError("Index out of bounds")

        if index < self.size // 2:
            trav = self.head
            for _ in range(index):
                trav = trav.next
        else:
            trav = self.tail
            for _ in range(self.size - 1, index, -1):
                trav = trav.prev
        return self._remove(trav)

    # Remove by value, O(n)
    def remove(self, obj):
        trav = self.head
        while trav:
            if obj is None and trav.data is None:
                self._remove(trav)
                return True
            elif obj == trav.data:
                self._remove(trav)
                return True
            trav = trav.next
        return False

    # Find index of a value, O(n)
    def index_of(self, obj):
        index = 0
        trav = self.head
        while trav:
            if obj is None and trav.data is None:
                return index
            elif obj == trav.data:
                return index
            trav = trav.next
            index += 1
        return -1

    # Contains value?
    def contains(self, obj):
        return self.index_of(obj) != -1

    # Iterator support
    def __iter__(self):
        trav = self.head
        while trav:
            yield trav.data
            trav = trav.next

    # Pretty print
    def __str__(self):
        values = []
        trav = self.head
        while trav:
            values.append(str(trav.data))
            trav = trav.next
        return "[ " + ", ".join(values) + " ]"
