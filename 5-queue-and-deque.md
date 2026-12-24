# 5. Queue dan Deque

Jika struktur data Stack bekerja dengan prinsip elemen yang terakhir masuk akan keluar paling awal, kondisi di dunia nyata sering kali menuntut aturan yang justru sebaliknya. Dalam sistem antrian, seperti di kasir atau loket layanan, orang yang datang lebih awal harus dilayani terlebih dahulu tanpa boleh ada yang menyerobot. Dokumen ini menguraikan konsep **Queue** dan varian serbagunanya, yaitu **Deque** (*Double-Ended Queue*), berdasarkan materi pembelajaran *05_queue_and_deque.mp4*, mencakup prinsip kerja, operasi dasar, efisiensi Big-O beserta pilihan implementasinya, penerapan nyata, hingga contoh program terpisah dalam bahasa Python.

---

## 1. Mengenal Queue dan Prinsip First In, First Out (FIFO)

**Queue** secara harfiah berarti antrian. Untuk memahami cara kerjanya, bayangkan situasi ketika seseorang sedang mengantri di loket tiket. Setiap orang yang baru datang selalu menempati posisi paling belakang, sementara orang yang pertama kali dilayani adalah orang yang berada di barisan paling depan karena ia datang paling awal.

Pola keluar-masuk inilah yang dikenal sebagai prinsip **FIFO** (*First In, First Out*), atau pertama masuk, pertama keluar. Dengan aturan ini, urutan data yang keluar dari Queue akan selalu sama persis dengan urutan saat data tersebut dimasukkan, berkebalikan dengan perilaku Stack yang membalik urutan data.

> **Inti Konsep:** Queue menerapkan aturan **FIFO (*First In, First Out*)**: data baru masuk dari ujung belakang, sedangkan data yang keluar dan dilayani selalu berasal dari ujung depan.

Untuk menjalankan aturan FIFO tersebut secara terstruktur, Queue menyediakan seperangkat operasi dasar yang bekerja di kedua ujung antrian.

---

## 2. Operasi Utama, Operasi Pelengkap, dan Efisiensi Queue

Pengelolaan data di dalam Queue bertumpu pada dua aksi utama untuk mengubah isi antrian dan dua aksi pelengkap untuk memeriksa kondisi antrian. Keempat operasi tersebut bekerja pada dua ujung antrian yang berbeda, yakni bagian **depan** dan bagian **belakang**.

### 2.1. Dua Aksi Utama dan Dua Aksi Pelengkap

Ketika data seperti nama `"Andi"`, `"Budi"`, dan `"Citra"` dimasukkan secara berurutan ke dalam antrian, proses pengeluarannya akan mengikuti urutan kedatangan yang sama. Tabel berikut merangkum keempat operasi dasar pada Queue beserta fungsi masing-masing.

| Kategori | Nama Operasi | Fungsi dan Arah Kerja |
| :--- | :--- | :--- |
| **Aksi Utama** | **Enqueue** | Memasukkan data baru ke bagian **belakang** antrian. |
| **Aksi Utama** | **Dequeue** | Mengeluarkan dan melayani data dari bagian **depan** antrian. |
| **Aksi Pelengkap** | **Peek** | Mengintip data yang berada di posisi paling **depan** tanpa mengeluarkannya. |
| **Aksi Pelengkap** | **isEmpty** | Mengecek apakah antrian sedang kosong atau berisi data. |

Keberadaan operasi `isEmpty` sangat penting, sama halnya seperti pada Stack. Jika program mencoba melakukan `dequeue` atau `peek` pada antrian yang kosong tanpa pengecekan terlebih dahulu, program berisiko mengalami error atau menghasilkan keluaran yang tidak semestinya.

### 2.2. Kompleksitas Big-O dan Batasan Akses

Apabila Queue dirancang menggunakan struktur pendukung yang tepat, operasi `enqueue`, `dequeue`, dan `peek` memiliki kompleksitas waktu konstan **$O(1)$**. Hal ini terjadi karena seluruh aksi tersebut hanya memanipulasi ujung depan atau ujung belakang antrian. Baik jumlah pengantri hanya 10 orang maupun mencapai 1 juta orang, jumlah tahapannya tetap sama.

Meskipun demikian, Queue memiliki batasan penting: kita tidak dapat langsung mengambil atau mengakses elemen yang berada di tengah-tengah antrian. Untuk menemukan data tertentu di dalam Queue, data-data di depannya harus dikeluarkan (`dequeue`) satu per satu terlebih dahulu, sehingga pencarian data di tengah memiliki kompleksitas **$O(n)$**.

### 2.3. Pilihan Struktur Pendukung: Array vs Linked List

Queue dapat dibangun menggunakan fondasi *Array* maupun *Linked List*, namun pilihan keduanya memberikan dampak performa yang berbeda pada operasi pengeluaran data:

* **Menggunakan Array Sederhana**: Ketika melakukan `dequeue`, program harus menghapus elemen paling depan. Sebagaimana sifat dasar *array*, penghapusan di posisi depan memicu pergeseran elemen-elemen di belakangnya sehingga kompleksitasnya menjadi **$O(n)$**.
* **Menggunakan Linked List**: Dengan menyimpan penunjuk untuk elemen depan dan elemen belakang, operasi `enqueue` cukup dilakukan dengan menyambung *node* baru di bagian belakang, sedangkan `dequeue` cukup dilakukan dengan melepas *node* paling depan. Keduanya berjalan dengan sangat cepat pada kompleksitas **$O(1)$**.

Oleh karena itu, ketika membutuhkan Queue yang cepat pada skala data besar, implementasi berbasis **Linked List** lebih disarankan dibandingkan *array* sederhana.

---

## 3. Deque (Double-Ended Queue): Antrian Dua Ujung yang Serbaguna

Selain Queue biasa, terdapat struktur data saudaranya yang lebih fleksibel bernama **Deque**, yang merupakan singkatan dari **Double-Ended Queue** atau antrian dua ujung. Jika Queue standar hanya mengizinkan data masuk dari belakang dan keluar dari depan, Deque dapat dianalogikan sebagai sebuah antrian yang memiliki **dua pintu** (satu pintu di depan dan satu pintu di belakang), di mana data bebas masuk maupun keluar melalui kedua ujung tersebut.

### 3.1. Empat Aksi Utama Deque

Karena kedua ujungnya terbuka untuk operasi pemasukan dan pengeluaran data, Deque memiliki empat aksi utama sebagai berikut:

1. **Push Front**: Memasukkan data baru melalui ujung **depan**.
2. **Push Back**: Memasukkan data baru melalui ujung **belakang**.
3. **Pop Front** *(pada materi disebut **Pop**)*: Mengeluarkan data dari ujung **depan**.
4. **Pop Back**: Mengeluarkan data dari ujung **belakang**.

### 3.2. Fleksibilitas Deque sebagai Stack dan Queue

Keunggulan utama Deque terletak pada kemampuannya untuk berperan ganda menjadi dua struktur data sekaligus, bergantung pada kombinasi pintu yang digunakan:

* **Berperan sebagai Stack**: Jika kita hanya menggunakan **satu pintu** untuk memasukkan sekaligus mengeluarkan data dari sisi yang sama (misalnya hanya `push back` dan `pop back`, atau hanya `push front` dan `pop front`), perilaku Deque akan identik dengan **Stack** (LIFO).
* **Berperan sebagai Queue**: Jika kita memasukkan data dari ujung belakang (`push back`) dan mengeluarkannya dari ujung depan (`pop front`), perilaku Deque akan identik dengan **Queue** (FIFO).

Dengan sifat dua ujungnya yang fleksibel tersebut, baik Queue maupun Deque memiliki peran spesifik ketika diterapkan ke dalam kasus nyata.

---

## 4. Penerapan Nyata Queue dan Deque

Kedua struktur data ini banyak dimanfaatkan untuk menyelesaikan persoalan pemrosesan data sehari-hari sesuai karakteristik alurnya masing-masing.

* **Penerapan Queue pada Antrian Print**: Saat beberapa dokumen dikirim ke mesin pencetak (*printer*), sistem mengelolanya dalam sebuah antrian. Dokumen yang pertama kali dikirim akan masuk ke antrian lebih dulu dan dicetak pertama kali sebelum dokumen berikutnya.
* **Penerapan Deque pada Pengecekan Kata Palindrom**: Kata palindrom adalah kata yang apabila dibaca dari depan maupun dari belakang tetap menghasilkan susunan huruf yang sama, seperti kata **`"katak"`** dan **`"tamat"`**. Dengan Deque, huruf-huruf dari kata tersebut dapat diperiksa dari kedua ujung (depan dan belakang) secara bersamaan untuk memastikan kesesuaiannya.

---

## 5. Simulasi Visual Alur Queue dan Deque

Diagram berikut memperlihatkan alur antrian satu arah (*First In, First Out*) pada **Queue** serta mekanisme dua pintu pada **Deque** saat memeriksa kata palindrom.

### 5.1. Alur Antrian FIFO pada Queue (`enqueue` dan `dequeue`)

```mermaid
graph LR
    In["Data Baru: Citra"] -->|"enqueue (Masuk Belakang)"| Q["Antrian: [Depan: Andi | Budi | Belakang: Citra]"]
    Q -->|"dequeue (Keluar Depan)"| Out["Dilayani Pertama: Andi"]

    style In fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px
    style Out fill:#d4edda,stroke:#28a745,stroke-width:2px
```

### 5.2. Simulasi Dua Pintu Deque untuk Pengecekan Palindrom (`"katak"`)

<div align="center">

```mermaid
graph TD
    D1["Deque Awal: [k, a, t, a, k]"] -->|"pop_front('k') == pop_back('k')"| D2["Sisa: [a, t, a]"]
    D2 -->|"pop_front('a') == pop_back('a')"| D3["Sisa 1 huruf: [t]"]
    D3 --> Res["Hasil: Palindrom (True)"]

    style Res fill:#d4edda,stroke:#28a745,stroke-width:2px
```

</div>

---

## 6. Ilustrasi Implementasi Program dalam Bahasa Python

*(Catatan: Kode program Python di bawah ini merupakan ilustrasi implementasi untuk mempraktikkan konsep Queue dan Deque dari materi sumber, yang dipisahkan berdasarkan jenis struktur data dan operasinya.)*

### 6.1. Queue: Implementasi Menggunakan Linked List ($O(1)$)

Implementasi berikut menggunakan *Linked List* yang menyimpan penunjuk `depan` dan `belakang` agar operasi `enqueue` dan `dequeue` berjalan dalam waktu konstan $O(1)$.

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class QueueLinkedList:
    def __init__(self):
        self.depan = None
        self.belakang = None

    # Aksi pelengkap: isEmpty - cek apakah antrian kosong
    def is_empty(self):
        return self.depan is None

    # Aksi utama: Enqueue - masuk dari belakang, O(1)
    def enqueue(self, data):
        node_baru = Node(data)
        if self.is_empty():
            self.depan = self.belakang = node_baru
        else:
            self.belakang.next = node_baru
            self.belakang = node_baru

    # Aksi utama: Dequeue - keluar dari depan, O(1)
    def dequeue(self):
        if self.is_empty():
            return "Antrian kosong!"
        data_keluar = self.depan.data
        self.depan = self.depan.next
        if self.depan is None:
            self.belakang = None
        return data_keluar

    # Aksi pelengkap: Peek - mengintip data paling depan, O(1)
    def peek(self):
        if self.is_empty():
            return "Antrian kosong!"
        return self.depan.data


# Contoh penggunaan Queue (Antrian Loket)
antrian = QueueLinkedList()
antrian.enqueue("Andi")
antrian.enqueue("Budi")
antrian.enqueue("Citra")

print("Terdepan saat ini (peek):", antrian.peek())
print("Dilayani pertama (dequeue):", antrian.dequeue())
print("Dilayani kedua (dequeue):", antrian.dequeue())
print("Apakah kosong (isEmpty)?", antrian.is_empty())
```

### 6.2. Queue: Implementasi Menggunakan Array Sederhana (`list` Python)

Implementasi berikut menggunakan `list` bawaan Python sebagai pendekatan *array* sederhana. Saat `dequeue` menghapus elemen di indeks `0`, elemen-elemen di belakangnya harus bergeser sehingga kompleksitasnya menjadi $O(n)$.

```python
class QueueArray:
    def __init__(self):
        self.data = []

    def is_empty(self):
        return len(self.data) == 0

    def enqueue(self, item):
        self.data.append(item)  # Masuk dari belakang

    def dequeue(self):
        if self.is_empty():
            return "Antrian kosong!"
        return self.data.pop(0)  # Keluar dari depan -> memicu pergeseran O(n)

    def peek(self):
        if self.is_empty():
            return "Antrian kosong!"
        return self.data[0]


# Contoh penggunaan Queue berbasis Array
antrian_print = QueueArray()
antrian_print.enqueue("Dokumen_1.pdf")
antrian_print.enqueue("Dokumen_2.pdf")

print("Sedang dicetak (dequeue):", antrian_print.dequeue())
print("Antrian berikutnya (peek):", antrian_print.peek())
```

### 6.3. Deque: Empat Operasi Utama (Push Front, Push Back, Pop Front, Pop Back)

Python menyediakan kelas `deque` pada modul `collections` yang mendukung operasi penambahan dan penghapusan di kedua ujung. Implementasi berikut memisahkan keempat aksi utama Deque agar mudah diamati.

```python
from collections import deque


class AntrianDuaUjung:
    def __init__(self):
        self.data = deque()

    # 1. Push Front: masuk dari depan
    def push_front(self, item):
        self.data.appendleft(item)

    # 2. Push Back: masuk dari belakang
    def push_back(self, item):
        self.data.append(item)

    # 3. Pop Front: keluar dari depan
    def pop_front(self):
        if not self.data:
            return "Deque kosong!"
        return self.data.popleft()

    # 4. Pop Back: keluar dari belakang
    def pop_back(self):
        if not self.data:
            return "Deque kosong!"
        return self.data.pop()


# Contoh penggunaan keempat operasi Deque
dq = AntrianDuaUjung()
dq.push_back("Budi")      # Isi: ['Budi']
dq.push_front("Andi")     # Isi: ['Andi', 'Budi']
dq.push_back("Citra")     # Isi: ['Andi', 'Budi', 'Citra']

print("Keluar dari depan (pop_front):", dq.pop_front())
print("Keluar dari belakang (pop_back):", dq.pop_back())
print("Sisa isi Deque:", list(dq.data))
```

### 6.4. Penerapan Deque untuk Pengecekan Kata Palindrom

Contoh berikut mengilustrasikan penggunaan Deque untuk memeriksa apakah sebuah kata merupakan palindrom (seperti `"katak"` atau `"tamat"`) dengan membandingkan huruf paling depan dan paling belakang secara berulang.

```python
from collections import deque


def cek_palindrom(kata):
    dq = deque(kata)

    while len(dq) > 1:
        huruf_depan = dq.popleft()   # Ambil dari depan (pop front)
        huruf_belakang = dq.pop()    # Ambil dari belakang (pop back)
        if huruf_depan != huruf_belakang:
            return False

    return True


print("Apakah 'katak' palindrom?", cek_palindrom("katak"))
print("Apakah 'tamat' palindrom?", cek_palindrom("tamat"))
print("Apakah 'antrian' palindrom?", cek_palindrom("antrian"))
```

---

## 7. Kesimpulan Praktis

Pemahaman terhadap **Queue** dan **Deque** membantu pengembang memilih alur pemrosesan data yang sesuai dengan kebutuhan aplikasi:

* Gunakan **Queue** ketika membutuhkan aturan antrian **FIFO** (*First In, First Out*), dengan operasi `enqueue` untuk masuk dari belakang dan `dequeue` untuk keluar dari depan.
* Gunakan **Deque** ketika membutuhkan fleksibilitas keluar-masuk dari kedua ujung (depan dan belakang), yang sekaligus dapat difungsikan sebagai Stack maupun Queue.
* Apabila mengutamakan kecepatan pemrosesan antrian pada data berskala besar, **Linked List** jauh lebih unggul daripada *Array* sederhana karena mampu menjaga operasi `enqueue` dan `dequeue` tetap berada pada kompleksitas $O(1)$.
