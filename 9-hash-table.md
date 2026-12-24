# 9. Hash Table

Pada pembahasan algoritma pencarian sebelumnya, Binary Search sudah mampu memangkas waktu pencarian hingga $O(\log n)$. Namun, masih ada cara yang jauh lebih cepat, yakni mencari data hanya dalam **satu langkah** tanpa peduli seberapa banyak jumlah datanya. Struktur data yang memungkinkan kecepatan tersebut adalah **Hash Table**. Dokumen ini mengulas cara kerja Hash Table berdasarkan materi *09_hash_table.mp4*, mulai dari peran *hash function*, penanganan *collision* dengan *chaining*, analisis kompleksitas serta keterbatasannya, perbandingannya dengan metode pencarian lain, hingga ilustrasi implementasi program Python yang dipisahkan per mekanisme.

---

## 1. Mengapa Hash Table Bisa Menemukan Data dalam Satu Langkah

Saat kita membuka daftar kontak di ponsel untuk mencari nomor teman, kita cukup mengetikkan kunci pencariannya dan nomor yang dicari langsung muncul. Kita tidak perlu memeriksa kontak satu per satu dari awal maupun membagi-bagi daftar kontak seperti pada Binary Search.

Di balik kemudahan tersebut terdapat cara kerja **Hash Table**: setiap data memiliki alamat penyimpanan tertentu yang dihitung menggunakan sebuah rumus. Ketika data yang sama ingin dicari kembali, sistem cukup menghitung ulang alamatnya menggunakan rumus tersebut, lalu langsung menuju ke lokasi penyimpanannya.

> **Inti Konsep:** Hash Table tidak mencari data dengan menelusuri isi penyimpanan satu per satu, melainkan langsung menghitung lokasi penyimpanannya berdasarkan rumus.

Kemampuan menentukan alamat penyimpanan secara langsung inilah yang bertumpu pada komponen inti bernama *hash function*.

---

## 2. Cara Kerja Hash Function, Collision, dan Chaining

Agar sebuah data bisa langsung ditempatkan dan ditemukan kembali, Hash Table menggunakan rumus pemetaan dan mekanisme penanganan tabrakan apabila dua data mengarah ke lokasi yang sama.

### 2.1. Peran Hash Function dalam Menentukan Alamat

**Hash Function** adalah rumus yang bertugas mengubah sebuah data menjadi nomor kotak penyimpanan. Sebagai contoh, bayangkan kita memiliki sebuah tabel dengan **5 kotak** penyimpanan yang diberi indeks dari **0 sampai dengan 4**, lalu kita ingin memasukkan angka `5`, `2`, `4`, `1`, dan `3` menggunakan rumus sederhana berupa sisa bagi angka dengan `5`:

* Angka `5` dibagi `5` menghasilkan sisa `0`, sehingga masuk ke **kotak 0**.
* Angka `2` dibagi `5` menghasilkan sisa `2`, sehingga masuk ke **kotak 2**.
* Angka `4` dibagi `5` menghasilkan sisa `4`, sehingga masuk ke **kotak 4**.
* Angka `1` dibagi `5` menghasilkan sisa `1`, sehingga masuk ke **kotak 1**.
* Angka `3` dibagi `5` menghasilkan sisa `3`, sehingga masuk ke **kotak 3**.

Ketika kita ingin mencari angka `5`, kita cukup menghitung kembali `5` dibagi `5` yang sisanya `0`, lalu langsung membuka kotak 0 dan data pun langsung ditemukan. Pencarian selesai dalam satu langkah tanpa perlu memeriksa kotak lainnya.

### 2.2. Terjadinya Collision dan Solusi Chaining

Masalah muncul apabila ada data baru yang hasil perhitungan *hash*-nya sama dengan data yang sudah lebih dulu masuk. Sebagai contoh, jika kita ingin menambahkan angka `8`, hasil sisa bagi `8` dengan `5` adalah `3`. Padahal, kotak 3 sudah diisi oleh angka `3`. Kondisi ketika dua data ingin masuk ke kotak yang sama ini disebut **collision** (tabrakan).

Untuk mengatasi *collision*, digunakan teknik bernama **chaining**. Melalui *chaining*, satu kotak penyimpanan dapat menampung lebih dari satu data yang disusun seperti sebuah daftar kecil (*mini-list*). Dengan cara ini, kotak 3 kini menyimpan daftar kecil berisi angka `3` dan angka `8`. Saat kita hendak mencari angka `8`, kita tetap menghitung sisa baginya dan langsung menuju kotak 3, lalu memeriksa isi daftar kecil di kotak tersebut satu per satu hingga angka `8` ditemukan. Cara ini tetap jauh lebih efisien dibandingkan harus memeriksa seluruh data dari awal tabel.

Keberadaan *hash function* dan *chaining* tersebut secara langsung memengaruhi seberapa cepat performa Hash Table pada kondisi rata-rata maupun kondisi terburuk.

---

## 3. Kompleksitas Big-O, Kelebihan, dan Keterbatasan Hash Table

Secara rata-rata, kompleksitas waktu pencarian pada Hash Table adalah **$O(1)$** (konstan). Artinya, data dapat ditemukan hanya dalam satu langkah meskipun jumlah datanya terus bertambah. Jika dibandingkan dengan Linear Search yang memiliki kompleksitas $O(n)$ dan Binary Search dengan $O(\log n)$, Hash Table unggul jauh lebih cepat untuk pencarian berbasis kunci.

Meskipun demikian, terdapat satu catatan penting: apabila *hash function* yang digunakan kurang bagus atau terlalu banyak *collision* yang terjadi, performa Hash Table akan menurun. Dalam **kasus terburuk** (*worst case*), kompleksitasnya dapat melambat hingga menjadi **$O(n)$** karena terlalu banyak data menumpuk di dalam daftar kecil pada kotak yang sama.

Selain risiko *collision*, Hash Table juga memiliki dua keterbatasan yang perlu dipertimbangkan sebelum memilihnya:

* **Membutuhkan memori ekstra**: Alokasi kotak-kotak penyimpanan pada Hash Table memerlukan ruang memori tambahan.
* **Data tidak tersimpan berurutan**: Berbeda dengan *array*, data di dalam Hash Table ditempatkan berdasarkan hasil rumus *hash*, sehingga urutannya tidak terjaga secara sekuensial.

Memahami kelebihan dan keterbatasan ini membantu kita menempatkan Hash Table secara tepat dibandingkan algoritma pencarian lainnya.

---

## 4. Perbandingan Linear Search, Binary Search, dan Hash Table

Ketiga pendekatan pencarian data yang telah dipelajari memiliki karakteristik, syarat, dan *trade-off* masing-masing. Tabel berikut merangkum perbandingan antara Linear Search, Binary Search, dan Hash Table sesuai materi sumber:

| Metode Pencarian | Kompleksitas Rata-Rata | Syarat Data | Kelebihan Utama | Keterbatasan Utama |
| :--- | :--- | :--- | :--- | :--- |
| **Linear Search** | $O(n)$ | Data bebas (tidak harus urut) | Paling sederhana dan bisa dipakai pada data apa saja | Pencarian paling lambat seiring bertambahnya data |
| **Binary Search** | $O(\log n)$ | Data harus sudah berurutan | Jauh lebih cepat dibanding Linear Search | Tidak bisa bekerja jika data masih acak |
| **Hash Table** | $O(1)$ (kasus terburuk $O(n)$) | Menggunakan kunci (*key*) | Paling cepat untuk pencarian berdasarkan kunci | Butuh memori ekstra, *hash function* yang bagus, dan data tidak berurutan |

Berdasarkan perbandingan tersebut, tidak ada satu metode yang mutlak terbaik untuk segala situasi; pilihan sangat bergantung pada kondisi data dan kebutuhan pencarian.

---

## 5. Simulasi Visual Hash Table

Diagram berikut menggambarkan bagaimana *hash function* (`angka % 5`) memetakan data langsung ke nomor kotak penyimpanan, serta bagaimana teknik *chaining* menangani tabrakan (*collision*).

### 6.1. Pemetaan Hash Function (`angka % 5`)

Setiap angka langsung dihitung indeks kotaknya sehingga pencarian dapat diselesaikan dalam satu langkah ($O(1)$).

<div align="center">

```mermaid
graph LR
    D5["Data: 5"] -->|"5 % 5 = 0"| K0["Kotak 0: 5"]
    D1["Data: 1"] -->|"1 % 5 = 1"| K1["Kotak 1: 1"]
    D2["Data: 2"] -->|"2 % 5 = 2"| K2["Kotak 2: 2"]
    D3["Data: 3"] -->|"3 % 5 = 3"| K3["Kotak 3: 3"]
    D4["Data: 4"] -->|"4 % 5 = 4"| K4["Kotak 4: 4"]
```

</div>

### 6.2. Simulasi Collision dan Solusi Chaining (Menambah Angka `8`)

Ketika angka `8` dimasukkan, hasil `8 % 5` adalah `3` yang bertabrakan dengan angka `3` di Kotak 3. Dengan *chaining*, Kotak 3 menyimpan daftar kecil berisi `3` dan `8`.

```mermaid
graph LR
    D3["Data: 3"] -->|"3 % 5 = 3"| K3["Kotak 3 (Mini-list)"]
    D8["Data baru: 8"] -->|"8 % 5 = 3 (Collision!)"| K3
    K3 --> L1["3"]
    L1 --> L2["8"]

    style D8 fill:#f8d7da,stroke:#dc3545,stroke-width:2px
    style K3 fill:#fff3cd,stroke:#ffc107,stroke-width:2px
    style L2 fill:#d4edda,stroke:#28a745,stroke-width:2px
```

---

## 6. Ilustrasi Implementasi Program dalam Bahasa Python

Bagian ini menyajikan contoh program ilustratif dalam bahasa pemrograman Python untuk mempraktikkan konsep Hash Table dari materi sumber. Setiap contoh dipisahkan berdasarkan jenis mekanismenya agar cara kerja *hash function*, penanganan *collision* dengan *chaining*, serta penggunaan *dictionary* bawaan Python dapat diamati secara mandiri.

### 6.1. Contoh Hash Function dan Pencarian Dasar $O(1)$

Ilustrasi berikut meniru contoh tabel berisi 5 kotak (indeks `0` hingga `4`) yang menyimpan angka `5, 2, 4, 1, 3` menggunakan rumus sisa bagi 5 (`angka % 5`), kemudian langsung mengambil angka `5` dalam satu langkah.

```python
# Membuat tabel dengan 5 kotak kosong (indeks 0 sampai 4)
ukuran_tabel = 5
tabel_hash = [None] * ukuran_tabel

def hash_function(angka):
    return angka % ukuran_tabel

# Memasukkan data 5, 2, 4, 1, 3 ke kotak masing-masing
data_masuk = [5, 2, 4, 1, 3]
for angka in data_masuk:
    indeks = hash_function(angka)
    tabel_hash[indeks] = angka

print("Isi tabel hash:", tabel_hash)

# Mencari angka 5 langsung ke kotaknya dalam 1 langkah
target = 5
indeks_target = hash_function(target)
print(f"Angka {target} ditemukan di kotak {indeks_target}:", tabel_hash[indeks_target])
```

### 6.2. Contoh Penanganan Collision dengan Chaining

Ilustrasi berikut menunjukkan cara mengatasi *collision* ketika angka `8` ditambahkan ke kotak 3 yang sudah berisi angka `3`. Setiap kotak diubah menjadi daftar kecil (*list*) sehingga dapat menampung lebih dari satu angka.

```python
# Membuat tabel dengan 5 kotak, setiap kotak berupa list kosong (chaining)
ukuran_tabel = 5
tabel_chaining = [[] for _ in range(ukuran_tabel)]

def hash_function(angka):
    return angka % ukuran_tabel

def tambah_data(angka):
    indeks = hash_function(angka)
    tabel_chaining[indeks].append(angka)

def cari_data(target):
    indeks = hash_function(target)
    # Cek satu per satu hanya pada daftar kecil di kotak hasil hash
    for item in tabel_chaining[indeks]:
        if item == target:
            return indeks
    return -1

for angka in [5, 2, 4, 1, 3, 8]:
    tambah_data(angka)

print("Isi tabel dengan chaining:", tabel_chaining)
print("Angka 8 ditemukan di kotak:", cari_data(8))
```

### 6.3. Contoh Hash Table Bawaan Python (`dictionary`)

Sebagaimana dijelaskan pada materi sumber, pengembang sebenarnya sudah sering menggunakan Hash Table tanpa menyadarinya melalui struktur data `dictionary` di Python. Ilustrasi berikut menunjukkan pencarian cepat berdasarkan kunci (*key*) untuk data kontak dan harga produk.

```python
# Contoh 1: Mencari nomor telepon berdasarkan nama
kontak = {
    "Andi": "0812-3456-7890",
    "Budi": "0813-9876-5432",
    "Siti": "0856-1122-3344"
}
print("Nomor Budi:", kontak["Budi"])

# Contoh 2: Mencari harga barang berdasarkan kode produk
harga_produk = {
    "PRD-01": 15000,
    "PRD-02": 32500,
    "PRD-03": 50000
}
print("Harga PRD-02:", harga_produk["PRD-02"])
```

Kemudahan pemetaan kunci ke nilai seperti pada `dictionary` di atas menjadi dasar dalam menentukan kapan Hash Table paling tepat digunakan di aplikasi nyata.

---

## 7. Kapan Menggunakan Hash Table dalam Pengembangan Aplikasi

Hash Table merupakan pilihan yang tepat apabila sebuah aplikasi perlu menyimpan data dan mencarinya dengan sangat cepat **berdasarkan kunci** (*key*). Contoh penggunaan yang umum ditemui antara lain pencarian nomor telepon berdasarkan nama pada daftar kontak, serta pencarian harga barang berdasarkan kode produk. Dalam praktik pemrograman sehari-hari, pengembang dapat langsung memanfaatkan struktur data bawaan yang berbasis Hash Table, seperti **object di JavaScript** maupun **dictionary di Python**, tanpa harus selalu membangun *hash function* dari nol.
