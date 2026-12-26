class Node:
    def __init__(self, data):
        self.data = data
        self.prev: Node | None = None
        self.next: Node | None = None


class DequeLinkedList:
    def __init__(self):
        self.depan: Node | None = None
        self.belakang: Node | None = None
        self.ukuran = 0

    def is_empty(self):
        return self.depan is None

    # 1. Push Front: masuk dari depan, O(1)
    def push_front(self, data):
        node_baru = Node(data)

        if self.depan is None:
            self.depan = self.belakang = node_baru
        else:
            node_baru.next = self.depan
            self.depan.prev = node_baru
            self.depan = node_baru

        self.ukuran += 1

    # 2. Push Back: masuk dari belakang, O(1)
    def push_back(self, data):
        node_baru = Node(data)

        if self.belakang is None:
            self.depan = self.belakang = node_baru
        else:
            node_baru.prev = self.belakang
            self.belakang.next = node_baru
            self.belakang = node_baru

        self.ukuran += 1

    # 3. Pop Front: keluar dari depan, O(1)
    def pop_front(self):
        if self.depan is None:
            return "Deque kosong!"

        data_keluar = self.depan.data
        self.depan = self.depan.next

        if self.depan is None:
            self.belakang = None
        else:
            self.depan.prev = None
        self.ukuran -= 1

        return data_keluar

    # 4. Pop Back: keluar dari belakang, O(1)
    def pop_back(self):
        if self.belakang is None:
            return "Deque kosong!"

        data_keluar = self.belakang.data

        self.belakang = self.belakang.prev

        if self.belakang is None:
            self.depan = None
        else:
            self.belakang.next = None

        self.ukuran -= 1

        return data_keluar

    def peek_front(self):
        if self.depan is None:
            return "Deque kosong!"
        return self.depan.data

    def peek_back(self):
        if self.belakang is None:
            return "Deque kosong!"
        return self.belakang.data

    def to_list(self):
        hasil = []
        sekarang = self.depan

        while sekarang is not None:
            hasil.append(sekarang.data)
            sekarang = sekarang.next
        return hasil


def cek_palindrom(kata):
    dq = DequeLinkedList()

    for huruf in kata:
        dq.push_back(huruf)

    while dq.ukuran > 1:
        huruf_depan = dq.pop_front()
        huruf_belakang = dq.pop_back()

        if huruf_depan != huruf_belakang:
            return False

    return True


# Contoh penggunaan keempat operasi Deque
dq = DequeLinkedList()
dq.push_back("Budi")  # Isi: ['Budi']
dq.push_front("Andi")  # Isi: ['Andi', 'Budi']
dq.push_back("Citra")  # Isi: ['Andi', 'Budi', 'Citra']

print("\nIsi awal Deque                  :", dq.to_list())
print("Keluar dari depan (pop_front)   :", dq.pop_front())
print("Keluar dari belakang (pop_back) :", dq.pop_back())
print("Sisa isi Deque                  :", dq.to_list())

# Contoh penerapan Deque untuk pengecekan palindrom
print("\nApakah 'katak' palindrom?", cek_palindrom("katak"))
print("Apakah 'tamat' palindrom?", cek_palindrom("tamat"))
print("Apakah 'hannah' palindrom?", cek_palindrom("hannah"))
print("Apakah 'antrian' palindrom?", cek_palindrom("antrian"))
