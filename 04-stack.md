# 4. Stack

Setiap kali pengguna menekan tombol `Ctrl + Z` untuk membatalkan ketikan atau mengeklik tombol *Back* di *browser*, sistem selalu mengembalikan aksi atau halaman yang paling terakhir dilakukan, bukan yang paling pertama. Perilaku tersebut bekerja berkat sebuah struktur data fundamental bernama **Stack**. Dokumen ini menguraikan konsep Stack berdasarkan materi pembelajaran *04_stack.mp4*, mencakup prinsip kerja *Last In, First Out* (LIFO), empat operasi dasar beserta kompleksitas Big-O masing-masing, batasan strukturalnya, contoh penerapan di dunia nyata, fondasi pembangunannya menggunakan *Array* maupun *Linked List*, serta ilustrasi program terpisah dalam bahasa Python.

---

## 1. Memahami Prinsip LIFO melalui Analogi Tumpukan Piring

Secara harfiah, **Stack** berarti tumpukan. Cara paling intuitif untuk membayangkan struktur data ini adalah dengan melihat tumpukan piring di dapur. Ketika ada piring baru yang dicuci, piring tersebut selalu diletakkan di posisi paling atas. Sebaliknya, saat hendak menggunakan piring, kita juga pasti mengambil piring yang berada di posisi paling atas. Kita tidak mungkin mengambil piring yang berada di tengah atau paling bawah karena hal itu dapat membuat seluruh tumpukan menjadi roboh.

Dari aturan fisik tumpukan piring tersebut lahirlah prinsip utama Stack yang disebut **LIFO** (*Last In, First Out*), yang berarti data yang **terakhir masuk akan menjadi yang pertama kali keluar**. Pembatasan akses yang hanya terjadi di bagian puncak tumpukan inilah yang membedakan Stack dari struktur data linier lainnya yang mengizinkan akses bebas di sembarang posisi.

> **Inti Konsep:** Stack menerapkan aturan **LIFO (*Last In, First Out*)**, yaitu elemen yang terakhir kali dimasukkan ke dalam tumpukan merupakan elemen yang pertama kali diambil keluar.

Untuk menjalankan prinsip LIFO tersebut secara terstruktur, Stack menyediakan sejumlah operasi standar yang berinteraksi langsung dengan bagian puncak tumpukan.

---

## 2. Operasi Utama dan Pelengkap pada Stack

Untuk mengelola data di dalam tumpukan secara aman dan terprediksi, materi sumber membagi operasi Stack menjadi dua kelompok: dua aksi utama untuk memodifikasi isi tumpukan dan dua aksi pelengkap untuk memeriksa kondisi tumpukan tanpa mengubah urutannya.

### 2.1. Dua Aksi Utama: `push` dan `pop`

Kedua aksi utama ini secara langsung mengubah jumlah elemen di dalam Stack melalui satu pintu yang sama, yaitu bagian paling atas:

* **Operasi `push` (Menaruh Data)**: Berfungsi untuk memasukkan data baru ke posisi paling atas tumpukan.
* **Operasi `pop` (Mengambil Data)**: Berfungsi untuk mengambil sekaligus mengeluarkan data yang berada di posisi paling atas tumpukan.

Sebagai ilustrasi alur kerja keduanya, bayangkan kita memasukkan piring `A`, lalu `B`, kemudian `C` ke dalam tumpukan menggunakan operasi `push`. Pada titik ini, piring `C` berada di urutan paling atas. Ketika operasi `pop` dijalankan secara berurutan, piring yang keluar pertama kali adalah `C`, disusul `B`, dan terakhir `A`. Pola ini memperlihatkan bahwa urutan keluarnya data dari Stack selalu berbalik arah dengan urutan masuknya.

### 2.2. Dua Aksi Pelengkap: `peek` dan `isEmpty`

Selain memasukkan dan mengeluarkan data, terdapat dua operasi pendukung yang menjaga keandalan program saat berinteraksi dengan Stack:

* **Operasi `peek` (Mengintip Data)**: Digunakan untuk melihat nilai data yang berada di posisi paling atas tanpa mengambil atau menghapusnya, sehingga posisi dan jumlah data di dalam tumpukan tetap utuh.
* **Operasi `isEmpty` (Mengecek Kekosongan)**: Digunakan untuk memeriksa apakah tumpukan dalam keadaan kosong atau tidak. Pengecekan ini sangat penting dilakukan sebelum memanggil operasi `pop`, karena mencoba mengambil data dari tumpukan yang sudah kosong dapat menyebabkan program mengalami *error* atau memberikan hasil yang tidak semestinya.

Keempat operasi di atas membentuk antarmuka standar Stack yang ringkas namun lengkap untuk mengendalikan alur data berbasis tumpukan.

| Operasi | Kategori | Fungsi Utama | Mengubah Isi Stack? |
| :--- | :--- | :--- | :--- |
| **`push`** | Aksi Utama | Menaruh data di posisi paling atas | Ya (menambah elemen) |
| **`pop`** | Aksi Utama | Mengambil dan mengeluarkan data paling atas | Ya (mengurangi elemen) |
| **`peek`** | Aksi Pelengkap | Melihat data paling atas tanpa mengambilnya | Tidak |
| **`isEmpty`** | Aksi Pelengkap | Mengecek apakah tumpukan kosong | Tidak |

Pembatasan seluruh operasi tersebut ke bagian teratas tumpukan berdampak langsung terhadap tingkat efisiensi langkah atau kompleksitas Big-O yang dimilikinya.

---

## 3. Efisiensi Big-O dan Batasan Struktural Stack

Karena seluruh aksi standar (`push`, `pop`, dan `peek`) hanya beroperasi pada satu titik di bagian paling atas, tingkat kerumitan tahapannya tidak dipengaruhi oleh seberapa banyak data yang sudah tersimpan di bawahnya. Baik tumpukan tersebut berisi 1.000 data maupun 1 juta data sekalipun, jumlah tahapan yang diperlukan untuk menaruh, mengambil, atau mengintip elemen teratas akan tetap sama. Oleh karena itu, operasi `push`, `pop`, dan `peek` memiliki kompleksitas **$O(1)$** atau konstan.

Namun, efisiensi tinggi di bagian puncak ini datang dengan satu batasan struktural yang jelas: pengguna tidak bisa langsung mengambil data yang berada di tengah atau di bagian paling bawah. Jika kita ingin mengambil piring `A` yang berada di dasar tumpukan, kita harus mengangkat satu per satu seluruh piring yang menindihnya dari atas. Akibatnya, aktivitas mencari atau menjangkau data tertentu di dalam Stack memiliki kompleksitas **$O(n)$** (linier).

Dengan karakteristik tersebut, Stack sangat ideal digunakan untuk mengelola data yang berfokus pada elemen terakhir yang masuk, bukan untuk skenario pencarian data di sembarang posisi. Sifat inilah yang langsung terlihat pada penerapannya di aplikasi nyata maupun cara membangunnya.

---

## 4. Penerapan Nyata dan Fondasi Implementasi Stack

Dalam pengembangan perangkat lunak sehari-hari, prinsip kerja Stack hadir pada fitur-fitur yang sangat akrab bagi pengguna sekaligus dapat dibangun di atas struktur data dasar yang sudah dikenal.

### 4.1. Contoh Penggunaan di Dunia Nyata

Dua fitur yang dijelaskan pada materi sumber memperlihatkan bagaimana perilaku LIFO bekerja secara langsung di balik antarmuka aplikasi:

1. **Fitur *Undo* (`Ctrl + Z`)**: Saat pengguna mengetik atau menghapus teks, setiap aksi yang dilakukan akan ditumpuk secara berurutan. Ketika pengguna menekan `Ctrl + Z`, aksi yang berada di posisi paling atas (yakni aksi yang paling terakhir dilakukan) akan langsung dibatalkan terlebih dahulu.
2. **Tombol *Back* di *Browser***: Setiap halaman web yang dikunjungi akan ditumpuk ke dalam riwayat navigasi. Saat pengguna menekan tombol *Back*, halaman teratas dikeluarkan sehingga pengguna kembali ke halaman yang dikunjungi tepat sebelumnya.

### 4.2. Membangun Stack dari Array atau Linked List

Secara teknis, Stack dapat dibangun menggunakan dua struktur data yang telah dibahas pada materi sebelumnya, yakni **Array** maupun **Linked List**, dan keduanya mampu mempertahankan kompleksitas konstan $O(1)$ apabila titik operasinya dipilih secara tepat:

* **Menggunakan Array**: Operasi `push` dilakukan dengan menambahkan data di bagian **ujung belakang**, sedangkan `pop` menghapus data dari bagian **ujung belakang**. Karena penambahan dan penghapusan di ujung belakang tidak menggeser elemen lain, tahapannya tetap konstan.
* **Menggunakan Linked List**: Operasi `push` dilakukan dengan menyisipkan data di bagian **depan (*head*)**, sedangkan `pop` menghapus data dari bagian **depan (*head*)**. Dengan mengarahkan operasi ke posisi depan, kedua aksi tersebut juga berjalan dalam kompleksitas $O(1)$ tanpa perlu menelusuri seluruh daftar.

---

## 5. Simulasi Visual Alur Prinsip LIFO pada Stack

Diagram berikut menggambarkan alur keluar-masuk data dengan prinsip *Last In, First Out* (LIFO) pada operasi `push` dan `pop`, serta penerapannya pada fitur *Undo*.

### 5.1. Alur `push` dan `pop` pada Tumpukan Piring (`A, B, C`)

```mermaid
graph LR
    S0["Kosong"] -->|"push(A)"| S1["[A]"]
    S1 -->|"push(B)"| S2["[A, B]"]
    S2 -->|"push(C)"| S3["Puncak: C | B | A"]
    S3 -->|"pop() -> Keluar C"| S4["Puncak: B | A"]
    S4 -->|"pop() -> Keluar B"| S5["Puncak: A"]

    style S3 fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px
    style S4 fill:#fff3cd,stroke:#ffc107,stroke-width:2px
```

### 5.2. Simulasi Fitur *Undo* (`Ctrl + Z`)

<div align="center">

```mermaid
graph TD
    A3["Puncak Stack: Hapus Kalimat (Terakhir Masuk)"] -->|"Tekan Ctrl + Z (pop)"| Cancel["Dibatalkan Pertama Kali"]
    A2["Tengah: Tambah Paragraf"] --> A3
    A1["Dasar: Ketik Judul (Pertama Masuk)"] --> A2

    style A3 fill:#f8d7da,stroke:#dc3545,stroke-width:2px
    style Cancel fill:#d4edda,stroke:#28a745,stroke-width:2px
```
</div>

---

## 6. Ilustrasi Implementasi Program dalam Bahasa Python

Bagian ini menyajikan contoh program ilustratif dalam bahasa pemrograman Python untuk mempraktikkan konsep Stack yang dibahas pada materi sumber. Kode program dipisahkan berdasarkan jenis operasi serta cara implementasinya agar mekanisme masing-masing dapat diamati secara mandiri.

### 6.1. Contoh Operasi Utama (`push` dan `pop`)

Ilustrasi berikut mempraktikkan skenario tumpukan piring `A`, `B`, dan `C` dari materi sumber. Terlihat bahwa urutan data yang keluar saat `pop` berbalik arah dengan urutan saat dimasukkan melalui `push`.

```python
tumpukan_piring = []

# Operasi push: menaruh piring A, B, lalu C ke paling atas
tumpukan_piring.append("Piring A")
tumpukan_piring.append("Piring B")
tumpukan_piring.append("Piring C")
print("Isi tumpukan setelah push:", tumpukan_piring)

# Operasi pop: mengambil piring dari posisi paling atas
print("Pop 1:", tumpukan_piring.pop())  # Keluar: Piring C
print("Pop 2:", tumpukan_piring.pop())  # Keluar: Piring B
print("Pop 3:", tumpukan_piring.pop())  # Keluar: Piring A
```

### 6.2. Contoh Operasi Pelengkap (`peek` dan `isEmpty`)

Ilustrasi berikut menunjukkan cara memeriksa apakah tumpukan kosong (`is_empty`) sebelum melakukan `pop` agar terhindar dari *error*, serta cara mengintip elemen paling atas (`peek`) tanpa menghapusnya dari tumpukan.

```python
def is_empty(stack):
    return len(stack) == 0

def peek(stack):
    if is_empty(stack):
        return None
    return stack[-1]

riwayat_aksi = ["Ketik Judul", "Tambah Paragraf", "Hapus Kalimat"]

print("Apakah stack kosong?", is_empty(riwayat_aksi))
print("Aksi paling atas (peek):", peek(riwayat_aksi))
print("Isi stack tetap utuh:", riwayat_aksi)

# Aman saat melakukan pop pada stack kosong
stack_kosong = []
if not is_empty(stack_kosong):
    stack_kosong.pop()
else:
    print("Stack kosong, operasi pop dibatalkan agar tidak error.")
```

### 6.3. Contoh Implementasi Stack Berbasis Array

Sesuai konsep pembangunan Stack dari Array pada materi sumber, operasi `push` menambah data di bagian ujung daftar dan `pop` menghapus data dari bagian ujung daftar sehingga keduanya berjalan konstan.

```python
class StackArray:
    def __init__(self):
        self.data = []

    def push(self, item):
        # Tambah data di ujung belakang
        self.data.append(item)

    def pop(self):
        if self.is_empty():
            return None
        # Hapus data dari ujung belakang
        return self.data.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.data[-1]

    def is_empty(self):
        return len(self.data) == 0

browser_history = StackArray()
browser_history.push("beranda.com")
browser_history.push("artikel.com")
print("Halaman saat ini (peek):", browser_history.peek())
print("Tekan Back (pop):", browser_history.pop())
print("Kembali ke halaman:", browser_history.peek())
```

### 6.4. Contoh Implementasi Stack Berbasis Linked List

Sesuai konsep pembangunan Stack dari Linked List pada materi sumber, operasi `push` menyisipkan data baru di posisi paling depan (*head*) dan `pop` menghapus data dari posisi paling depan (*head*) agar tetap memiliki kompleksitas $O(1)$.

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class StackLinkedList:
    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head is None

    def push(self, data):
        # Sisipkan data baru di posisi paling depan (head)
        node_baru = Node(data)
        node_baru.next = self.head
        self.head = node_baru

    def pop(self):
        if self.is_empty():
            return None
        # Ambil dan hapus data dari posisi paling depan (head)
        data_teratas = self.head.data
        self.head = self.head.next
        return data_teratas

    def peek(self):
        if self.is_empty():
            return None
        return self.head.data

stack_ll = StackLinkedList()
stack_ll.push("A")
stack_ll.push("B")
stack_ll.push("C")
print("Elemen teratas (peek):", stack_ll.peek())
print("Ambil elemen teratas (pop):", stack_ll.pop())
print("Elemen teratas sekarang:", stack_ll.peek())
```
