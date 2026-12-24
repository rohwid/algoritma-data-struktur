# 3. Linked List

Pada pembahasan sebelumnya mengenai *array*, diketahui bahwa menyelipkan data di bagian paling depan merupakan operasi yang berat karena seluruh data di belakangnya harus digeser satu per satu. Materi pembelajaran *03_linked_list.mp4* memperkenalkan **Linked List** sebagai struktur data alternatif yang mampu menyisipkan data di bagian depan dengan jumlah tahapan yang tetap, bahkan ketika jumlah datanya sudah mencapai satu juta sekalipun. Namun, keunggulan ini tidak datang secara cuma-cuma karena ada kompromi performa dan memori yang harus dibayar. Dokumen ini menguraikan konsep dasar Linked List, cara kerja setiap operasinya beserta kompleksitas Big-O, perbandingannya dengan *array*, serta ilustrasi implementasi programnya dalam bahasa Python yang dipisahkan per jenis operasi.

---

## 1. Mengapa Linked List Tidak Harus Berjejer di Memori

Berbeda dengan *array* yang mewajibkan seluruh datanya disimpan secara berjejer di dalam memori, data pada Linked List tidak harus diletakkan berdekatan. Sebagai gantinya, setiap unit data di dalam Linked List menyimpan alamat untuk menunjuk ke lokasi data berikutnya. Pendekatan penyimpanan yang terhubung melalui alamat inilah yang membebaskan Linked List dari keharusan menggeser elemen saat terjadi penambahan data di awal daftar.

### 1.1. Analogi Rumah Tersebar dan Komponen Utama

Untuk menggambarkan cara kerja penyimpanan yang tidak berjejer tersebut, materi sumber menggunakan analogi sekumpulan teman yang rumahnya tersebar di seluruh kota. Dalam skenario ini, kita tidak memegang daftar alamat semua teman sekaligus, melainkan hanya memegang alamat **Andi**. Selanjutnya, Andi yang memegang alamat **Budi**, Budi memegang alamat **Citra**, dan rantai alamat ini berlanjut seterusnya hingga orang paling terakhir yang tidak lagi memegang alamat selanjutnya.

Dari analogi tersebut, terdapat tiga istilah fundamental yang membentuk struktur Linked List:

* **Node**: Satu kesatuan yang berisi data beserta catatan alamat menuju data berikutnya (analoginya adalah satu orang teman beserta catatan alamat teman selanjutnya).
* **Pointer**: Catatan alamat itu sendiri yang berfungsi menunjuk ke posisi *node* berikutnya.
* **Head**: Alamat pertama yang kita pegang sebagai pintu masuk atau penanda awal dari keseluruhan Linked List.

Memahami ketiga komponen ini menjadi kunci untuk melihat mengapa sebagian operasi pada Linked List berjalan sangat cepat sementara operasi lainnya justru melambat.

---

## 2. Mekanisme Operasi dan Kompleksitas Big-O

Cara penyimpanan berbasis rantai *pointer* membuat setiap operasi pada Linked List memiliki karakteristik kompleksitas Big-O yang unik. Perbedaan paling mencolok terlihat ketika membandingkan operasi akses data secara berurutan dengan operasi penambahan atau penghapusan data di bagian depan.

### 2.1. Mengakses Data Berdasarkan Urutan ($O(n)$)

Ketika ingin mengakses data pada posisi tertentu, misalnya ingin bertemu **Dina**, kita tidak bisa langsung melompat menuju alamat Dina seperti saat mengambil data menggunakan indeks pada *array*. Hal ini terjadi karena tidak ada rumus langsung untuk mengetahui alamat Dina sejak awal. Satu-satunya cara adalah menelusuri rantai alamat mulai dari *head*: melewati Andi terlebih dahulu, lalu ke Budi, lanjut ke Citra, hingga akhirnya tiba di Dina.

Jika terdapat satu juta *node* dan data yang dicari berada di posisi paling ujung, program harus melewati seluruh *node* sebelumnya satu per satu. Oleh karena itu, operasi mengambil data berdasarkan urutan pada Linked List memiliki kompleksitas **$O(n)$**.

### 2.2. Menyisipkan dan Menghapus Data di Depan ($O(1)$)

Sebaliknya, menyelipkan data baru di bagian paling depan justru berjalan sangat efisien. Jika **Hana** ingin menjadi orang paling depan dalam rantai tersebut, tidak ada satu pun data lama yang perlu digeser. Operasi ini selalu selesai hanya dalam dua langkah tetap:

1. **Tautkan ke elemen pertama lama**: Hana diberikan alamat Andi (yang sebelumnya berada di posisi paling depan).
2. **Perbarui penunjuk awal (*head*)**: Alamat yang kita pegang (*head*) diganti menjadi mengarah ke alamat Hana.

Baik jumlah datanya hanya 10 maupun sudah mencapai satu juta sekalipun, jumlah tahapannya tetap dua langkah, sehingga penyisipan di depan memiliki kompleksitas **$O(1)$**. Prinsip yang sama berlaku saat menghapus data paling depan: kita cukup mengubah alamat yang dipegang oleh *head* agar langsung mengarah ke orang kedua, yang juga berjalan dalam **$O(1)$**.

### 2.3. Menyisipkan Data di Tengah ($O(n)$)

Kondisi berbeda muncul saat hendak menyisipkan data di bagian tengah, misalnya menempatkan **Gita** di antara Budi dan Citra. Proses penyambungan ulang alamatnya sebenarnya berlangsung sangat cepat dengan langkah berikut:

1. **Sambungkan ke elemen berikutnya**: Alamat Citra diberikan kepada Gita.
2. **Arahkan elemen sebelumnya ke elemen baru**: Alamat yang dipegang Budi diubah agar menunjuk ke Gita.

Meskipun proses penyambungan *pointer* tersebut singkat, terdapat satu hal penting yang memengaruhi kompleksitas keseluruhannya: untuk menemukan posisi Budi terlebih dahulu, penelusuran tetap harus dimulai dari awal (*head*). Akibatnya, tahap pencarian posisi tersebut tetap membutuhkan waktu **$O(n)$**, sehingga operasi menyisipkan data di tengah secara keseluruhan memiliki kompleksitas **$O(n)$**.

> **Inti Konsep:** Linked List sangat unggul saat memodifikasi data di bagian depan ($O(1)$), tetapi kehilangan kemampuan akses acak secara langsung karena harus menelusuri rantai *pointer* dari *head* ($O(n)$).

---

## 3. Harga yang Harus Dibayar dan Perbandingan dengan Array

Meskipun mampu menyisipkan data di depan secara instan, materi sumber menegaskan bahwa ada tiga keterbatasan utama (atau "harga yang harus dibayar") ketika memilih Linked List dibandingkan *array*:

* **Akses urutan lebih lambat**: Mengambil data berdasarkan urutan di Linked List membutuhkan kompleksitas $O(n)$, sangat kontras dengan *array* yang mampu mengambil data lewat indeks dalam $O(1)$.
* **Kebutuhan memori lebih besar**: Setiap *node* tidak hanya menyimpan nilai datanya, tetapi juga harus menyimpan alamat tambahan (*pointer*), sehingga konsumsi memorinya lebih besar.
* **Pembacaan memori kurang optimal di praktik nyata**: Karena lokasi data pada Linked List tersebar dan tidak berjejer, dalam praktiknya *array* sering kali terasa lebih cepat sebab data yang letaknya berdekatan lebih mudah dibaca oleh komputer.

Oleh sebab itu, materi sumber membandingkan kedua struktur data ini pada empat jenis operasi dasar guna membantu menentukan pilihan yang tepat sesuai kebutuhan aplikasi.

| Operasi | Array / Dynamic Array | Linked List | Catatan Penting |
| :--- | :--- | :--- | :--- |
| **Mengambil data berdasarkan indeks** | **$O(1)$** | $O(n)$ | Array dapat langsung menghitung posisi; Linked List harus menelusuri dari *head*. |
| **Menyisipkan dan menghapus data di depan** | $O(n)$ | **$O(1)$** | Array harus menggeser data; Linked List cukup mengubah dua tautan *pointer*. |
| **Menyisipkan dan menghapus data di tengah** | $O(n)$ | $O(n)$ | Array perlu menggeser data; Linked List perlu mencari posisinya dari awal terlebih dahulu. |
| **Mencari nilai acak** | $O(n)$ | $O(n)$ | Keduanya harus memeriksa elemen satu per satu hingga nilai ditemukan. |

Berdasarkan perbandingan tersebut, tidak ada satu struktur data yang mutlak paling unggul untuk semua kasus. Untuk mayoritas kebutuhan umum, *array* atau *dynamic array* lebih cocok digunakan karena akses indeksnya cepat dan tata letak memorinya berdekatan. Sementara itu, manfaat Linked List akan sangat terasa apabila aplikasi sering melakukan operasi menyisipkan atau menghapus data di bagian depan atau di bagian tengah.

---

## 4. Simulasi Visual Linked List

Diagram berikut menggambarkan cara kerja rantai *node* dan *pointer* pada Linked List, serta bagaimana operasi penyisipan di depan maupun di tengah mengubah arah tautan alamat tanpa menggeser data.

### 5.1. Struktur Rantai Dasar (`Andi -> Budi -> Citra -> Dina`)

```mermaid
graph LR
    H["Head"] --> A["Andi | next"]
    A --> B["Budi | next"]
    B --> C["Citra | next"]
    C --> D["Dina | None"]
```

### 5.2. Simulasi Menyisipkan `Hana` di Depan ($O(1)$)

`Hana` cukup ditautkan ke alamat `Andi` (*head* lama), lalu `Head` dipindahkan ke `Hana`. Seluruh *node* lain tetap di tempatnya tanpa pergeseran.

```mermaid
graph LR
    H["Head (Diperbarui)"] --> N["Hana | next"]
    N -->|"Langkah 1: tautkan ke head lama"| A["Andi | next"]
    A --> B["Budi | next"]
    B --> C["Citra | next"]
    C --> D["Dina | None"]

    style N fill:#d4edda,stroke:#28a745,stroke-width:2px
```

### 5.3. Simulasi Menyisipkan `Gita` di Tengah ($O(n)$)

Untuk menempatkan `Gita` di antara `Budi` dan `Citra`, program harus menelusuri rantai dari `Head` untuk menemukan `Budi` ($O(n)$), lalu menyambungkan ulang *pointer*-nya.

```mermaid
graph LR
    H["Head"] -->|"Telusuri dari awal O(n)"| A["Andi | next"]
    A --> B["Budi | next"]
    B -->|"Langkah 2: arahkan ke Gita"| G["Gita | next"]
    G -->|"Langkah 1: sambungkan ke Citra"| C["Citra | next"]
    C --> D["Dina | None"]

    style G fill:#d4edda,stroke:#28a745,stroke-width:2px
```

---

## 5. Ilustrasi Implementasi Program dalam Bahasa Python

Kode program Python berikut disusun sebagai ilustrasi untuk mempraktikkan struktur dan setiap operasi Linked List yang dibahas pada materi sumber. Setiap contoh dipisahkan berdasarkan jenis operasinya agar mekanisme manipulasi *node*, *pointer*, dan *head* dapat diamati secara mandiri.

### 5.1. Struktur Dasar Node dan Linked List

Bagian ini mendefinisikan komponen pembentuk Linked List, yaitu `Node` (yang menyimpan `data` dan `pointer` bernama `next`) serta penunjuk `head` sebagai awal rantai.

```python
class Node:
    def __init__(self, data):
        self.data = data  # Data yang disimpan (misal: nama teman)
        self.next = None  # Pointer ke alamat node berikutnya


class LinkedList:
    def __init__(self):
        self.head = None  # Alamat pertama yang kita pegang

    def tampilkan(self):
        sekarang = self.head
        hasil = []
        while sekarang is not None:
            hasil.append(sekarang.data)
            sekarang = sekarang.next
        print(" -> ".join(hasil) if hasil else "Kosong")
```

### 5.2. Contoh Akses Data Berdasarkan Urutan ($O(n)$)

Implementasi berikut menggambarkan cara mencari elemen berdasarkan urutannya (misalnya mencari teman di indeks urutan ke-3 seperti Dina). Program harus melangkah satu per satu dari `head` hingga mencapai posisi yang dituju.

```python
def ambil_berdasarkan_urutan(linked_list, target_indeks):
    sekarang = linked_list.head
    indeks = 0

    while sekarang is not None:
        if indeks == target_indeks:
            return sekarang.data
        sekarang = sekarang.next
        indeks += 1

    return None  # Indeks melebihi panjang list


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

print("Data pada urutan ke-3:", ambil_berdasarkan_urutan(ll, 3))
```

### 5.3. Contoh Menyisipkan Data di Depan ($O(1)$)

Implementasi berikut meniru skenario menyisipkan **Hana** di posisi paling depan. Hanya ada dua langkah tetap tanpa menggeser *node* lain: mengarahkan `next` milik Hana ke `head` lama, lalu memindahkan `head` ke Hana.

```python
def sisip_di_depan(linked_list, data_baru):
    node_baru = Node(data_baru)
    node_baru.next = linked_list.head  # Langkah 1: Hana pegang alamat Andi
    linked_list.head = node_baru       # Langkah 2: Head diganti ke Hana


# Contoh penggunaan
ll = LinkedList()
andi = Node("Andi")
budi = Node("Budi")
ll.head = andi
andi.next = budi

print("Sebelum sisip di depan:")
ll.tampilkan()

sisip_di_depan(ll, "Hana")
print("Setelah sisip 'Hana' di depan:")
ll.tampilkan()
```

### 5.4. Contoh Menghapus Data di Depan ($O(1)$)

Implementasi berikut memperlihatkan penghapusan elemen paling depan dengan cara langsung memindahkan `head` ke *node* kedua.

```python
def hapus_di_depan(linked_list):
    if linked_list.head is not None:
        linked_list.head = linked_list.head.next  # Head langsung mengarah ke node kedua


# Contoh penggunaan
ll = LinkedList()
hana = Node("Hana")
andi = Node("Andi")
budi = Node("Budi")
ll.head = hana
hana.next = andi
andi.next = budi

print("Sebelum hapus di depan:")
ll.tampilkan()

hapus_di_depan(ll)
print("Setelah hapus di depan:")
ll.tampilkan()
```

### 5.5. Contoh Menyisipkan Data di Tengah ($O(n)$)

Implementasi berikut menggambarkan penyisipan **Gita** tepat setelah **Budi** (di antara Budi dan Citra). Program harus menelusuri rantai dari `head` untuk menemukan posisi Budi terlebih dahulu ($O(n)$), baru kemudian menyambungkan ulang *pointer*-nya.

```python
def sisip_setelah_target(linked_list, target_data, data_baru):
    sekarang = linked_list.head

    # Cari posisi target mulai dari head -> O(n)
    while sekarang is not None and sekarang.data != target_data:
        sekarang = sekarang.next

    if sekarang is not None:
        node_baru = Node(data_baru)
        node_baru.next = sekarang.next  # Langkah 1: Gita pegang alamat Citra
        sekarang.next = node_baru       # Langkah 2: Budi diarahkan ke Gita


# Contoh penggunaan
ll = LinkedList()
andi = Node("Andi")
budi = Node("Budi")
citra = Node("Citra")
ll.head = andi
andi.next = budi
budi.next = citra

print("Sebelum sisip di tengah:")
ll.tampilkan()

sisip_setelah_target(ll, "Budi", "Gita")
print("Setelah sisip 'Gita' setelah 'Budi':")
ll.tampilkan()
```
