class Node:
    def __init__(self, data):
        self.data = data  # Data yang disimpan (misal: nama teman)
        self.next: Node | None = None  # Pointer ke alamat node berikutnya


class LinkedList:
    def __init__(self):
        self.head: Node | None = None  # Alamat pertama yang kita pegang

    def tampilkan(self):
        sekarang = self.head
        hasil = []
        while sekarang is not None:
            hasil.append(sekarang.data)
            sekarang = sekarang.next
        return " -> ".join(hasil) if hasil else "Kosong"


# ----


def ambil_berdasarkan_urutan(linked_list, target_indeks):
    sekarang = linked_list.head
    indeks = 0

    while sekarang is not None:
        if indeks == target_indeks:
            return sekarang.data
        sekarang = sekarang.next
        indeks += 1

    return None  # Indeks melebihi panjang list


def sisip_depan(linked_list, data_baru):
    node_baru = Node(data_baru)
    node_baru.next = linked_list.head  # Langkah 1: Hana pegang alamat Andi
    linked_list.head = node_baru  # Langkah 2: Head diganti ke Hana


def hapus_depan(linked_list):
    if linked_list.head is not None:
        linked_list.head = linked_list.head.next  # Head langsung mengarah ke node kedua


def sisip_setelah_target(linked_list, target_data, data_baru):
    sekarang = linked_list.head

    # Cari posisi target mulai dari head -> O(n)
    while sekarang is not None and sekarang.data != target_data:
        sekarang = sekarang.next

    if sekarang is not None:
        node_baru = Node(data_baru)
        node_baru.next = sekarang.next  # Langkah 1: Gita pegang alamat Citra
        sekarang.next = node_baru  # Langkah 2: Budi diarahkan ke Gita


# Contoh penggunaan
ll = LinkedList()
andi = Node("Andi")
budi = Node("Budi")
citra = Node("Citra")
dina = Node("Dina")

ll.head = andi
andi.next = budi
budi.next = citra
citra.next = dina

print("\n### Tampilkan data")
print(f"Node saat ini                       : {ll.tampilkan()}")

print("\n### Akses Data berdasarkan Indeks -> O(n)")
print(f"Data pada urutan ke-3               : {ambil_berdasarkan_urutan(ll, 3)}")

print("\n### Sisipkan data di depan -> O(1)")
print(f"Node saat ini                       : {ll.tampilkan()}")
sisip_depan(ll, "Hana")
print(f"Setelah sisip 'Hana' di depan       : {ll.tampilkan()}")

print("\n### Hapus data di depan -> O(1)")
print(f"Node saat ini                       : {ll.tampilkan()}")
hapus_depan(ll)
print(f"Setelah hapus di depan              : {ll.tampilkan()}")

print("\n### Sisipkan data di tengah -> O(n)")
print(f"Node saat ini                       : {ll.tampilkan()}")
sisip_setelah_target(ll, "Budi", "Gita")
print(f"Setelah sisip 'Gita' setelah 'Budi' : {ll.tampilkan()}")
