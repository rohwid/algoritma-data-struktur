class Node:
    def __init__(self, data):
        self.data = data
        self.next: Node | None = None


class QueueLinkedList:
    def __init__(self):
        self.depan: Node | None = None
        self.belakang: Node | None = None

    # Aksi pelengkap: isEmpty - cek apakah antrian kosong
    def is_empty(self):
        return self.depan is None

    # Aksi utama: Enqueue - masuk dari belakang, O(1)
    def enqueue(self, data):
        node_baru = Node(data)

        if self.belakang is None:
            self.depan = self.belakang = node_baru
        else:
            self.belakang.next = node_baru  # next node of current node is new node
            self.belakang = node_baru  # new node is current node

    # Aksi utama: Dequeue - keluar dari depan, O(1)
    def dequeue(self):
        if self.depan is None:
            return "Antrian kosong!"

        else:
            data_keluar = self.depan.data
            self.depan = self.depan.next

            if self.depan is None:
                self.belakang = None

            return data_keluar

    # Aksi pelengkap: Peek - mengintip data paling depan, O(1)
    def peek(self):
        if self.depan is None:
            return "Antrian kosong!"
        return self.depan.data

    def to_list(self):
        hasil = []
        sekarang = self.depan
        while sekarang is not None:
            hasil.append(sekarang.data)
            sekarang = sekarang.next
        return hasil


# Contoh penggunaan Queue (Antrian Loket)
antrian = QueueLinkedList()
antrian.enqueue("Andi")
antrian.enqueue("Budi")
antrian.enqueue("Citra")

print("\nIsi antrian                :", antrian.to_list())
print("Terdepan saat ini (peek)   :", antrian.peek())
print("Dilayani pertama (dequeue) :", antrian.dequeue())
print("Dilayani kedua (dequeue)   :", antrian.dequeue())
print("Antrian kosong (isEmpty)   :", antrian.is_empty())
print("Dilayani ketiga (dequeue)  :", antrian.dequeue())
print("Antrian kosong (isEmpty)   :", antrian.is_empty())
print("Dilayani ketiga (dequeue)  :", antrian.dequeue())
print("Sisa antrian               :", antrian.to_list())
