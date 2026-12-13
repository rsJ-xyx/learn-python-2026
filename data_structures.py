class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

    def __repr__(self):
        return f"Node({self.value})"
class Stack:
    def __init__(self):
        self.items = []

    def push(self, value):
        """入栈。O(1)"""
        self.items.append(value)

    def pop(self):
        """出栈并返回。O(1)"""
        return self.items.pop()

    def peek(self):
        """看一眼栈顶但不弹出。O(1)"""
        return self.items[-1]

    def is_empty(self):
        return not self.items

    def __len__(self):
        return len(self.items)
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, value):
        """尾部追加。O(n)"""
        node = Node(value)
        self.size += 1

        if self.head is None:
            self.head = node
            return

        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = node



    def __len__(self):
        return self.size


    def __iter__(self):
        cur = self.head
        while cur is not None:
            yield cur.value
            cur = cur.next


    def to_list(self):
        return list(self)

    def insert(self,index,value):
        node = Node(value)
        self.size += 1
        if self.head is None or index == 0:
            node.next = self.head
            self.head = node
            return

        cur = self.head
        for i in range(index-1):
            if cur.next is None:
                break
            cur = cur.next

        node.next = cur.next
        cur.next = node

    def delete(self,value):
        if self.head is None:
            return False
        cur = self.head
        prev = None
        while cur is not None:
            if cur.value == value:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                self.size -= 1
                return True
            prev = cur
            cur = cur.next
        return False

    def reverse(self):
        if self.head is None or self.head.next is None:
            return
        prev = None
        cur = self.head
        nxt = cur.next
        while nxt is not None:
            cur.next = prev
            prev = cur
            cur = nxt
            nxt = cur.next
        cur.next = prev
        self.head = cur
class HashMap:
            def __init__(self, capacity=8):
                self.capacity = capacity
                self.buckets = [[] for _ in range(capacity)]
                self.size = 0

            def _index(self, key):
                """算出 key 应该落在哪个桶。O(1)"""
                return hash(key) % self.capacity

            def put(self, key, value):
                """把key和value存入哈希表。O(1)"""
                bucket = self.buckets[self._index(key)]
                for index, (k, v) in enumerate(bucket):
                    if key == k:
                        bucket[index] = (key, value)
                        return
                if self.size / self.capacity > 0.75:
                    self._resize()
                bucket = self.buckets[self._index(key)]
                bucket.append((key, value))
                self.size += 1

            def get(self, key):
                """取出key对应的value。O(1)"""
                if self.buckets[self._index(key)]:
                    for (k, v) in self.buckets[self._index(key)]:
                        if k == key:
                            return v
                raise KeyError(key)

            def delete(self, key):
                """删除key对应的value。O(1)"""
                if not self.buckets[self._index(key)]:
                    return False
                for j, (k, v) in enumerate(self.buckets[self._index(key)]):
                    if k == key:
                        del self.buckets[self._index(key)][j]
                        self.size -= 1
                        return True
                return False

            def __len__(self):
                return self.size

            def __contains__(self, key):
                return any(k == key for k, _ in self.buckets[self._index(key)])

            def _resize(self):
                old_pairs = [pair for bucket in self.buckets for pair in bucket]
                self.capacity *= 2
                self.buckets = [[] for _ in range(self.capacity)]
                self.size = 0

                for k, v in old_pairs:
                    index = hash(k) % self.capacity
                    self.buckets[index].append((k, v))
                    self.size += 1
