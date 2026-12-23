"""Câu 2 & Câu 6: Hàng đợi hỗ trợ kỹ thuật cài bằng danh sách liên kết đơn."""


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self._size == 0

    def peek(self):
        """Có sẵn."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn."""
        kq = []
        cur = self.head
        while cur is not None:
            kq.append(cur.value)
            cur = cur.next
        return kq

    def enqueue(self, value):
        # HOAN_THIEN (Câu 2a)
        nut_moi = Node(value)
        if self.is_empty():
            self.head = nut_moi
            self.tail = nut_moi
        else:
            self.tail.next = nut_moi
            self.tail = nut_moi
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("hang doi rong")
        gia_tri = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return gia_tri

    def size(self):
        # HOAN_THIEN (Câu 2c)
        return self._size

    def roi_hang(self, value):
        prev = None
        curr = self.head

        while curr is not None:
            if curr.value == value:
                if prev is None:
                    self.head = curr.next
                else:
                    prev.next = curr.next

                if curr is self.tail:
                    self.tail = prev

                self._size -= 1
                if self.head is None:
                    self.tail = None
                return True

            prev = curr
            curr = curr.next

        return False

    def huy_yeu_cau(self, ma):
        return self.roi_hang(ma)