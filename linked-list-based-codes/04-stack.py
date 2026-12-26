class Node:
    def __init__(self, data):
        self.data = data
        self.next: Node | None = None


class StackLinkedList:
    def __init__(self):
        self.head: Node | None = None

    def is_empty(self):
        return self.head is None

    def push(self, data: str):
        # Sisipkan data baru di posisi paling depan (head)
        node_baru = Node(data)
        node_baru.next = self.head
        self.head = node_baru

    def pop(self):
        if self.is_empty():
            return None
        elif self.head is not None:
            # Ambil dan hapus data dari posisi paling depan (head)
            data_teratas = self.head.data
            self.head = self.head.next
            return data_teratas

    def peek(self):
        if self.is_empty():
            return None
        elif self.head is not None:
            return self.head.data


stack_ll = StackLinkedList()
stack_ll.push("A")
stack_ll.push("B")
stack_ll.push("C")

print("Elemen teratas (peek).     :", stack_ll.peek())
print("Ambil elemen teratas (pop) :", stack_ll.pop())
print("Elemen teratas sekarang.   :", stack_ll.peek())
