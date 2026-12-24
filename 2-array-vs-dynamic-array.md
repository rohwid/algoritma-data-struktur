# 2. Array vs Dynamic Array

Meskipun *array* merupakan salah satu struktur data yang paling sering digunakan dalam pemrograman, terdapat perilaku performa yang tampak kontradiktif: mengambil data dari jutaan elemen dapat berlangsung sangat cepat, tetapi menyisipkan satu data saja di bagian paling depan bisa membuat program terasa sangat lambat. Perbedaan drastis ini bukanlah kebetulan, melainkan konsekuensi langsung dari cara *array* disimpan di dalam memori komputer. Dokumen ini menguraikan cara kerja *array* biasa dan *dynamic array* berdasarkan materi pembelajaran *02_array_vs_dynamic_array.mp4*, menganalisis kompleksitas Big-O untuk setiap operasinya, serta menyajikan ilustrasi implementasi terpisah dalam bahasa pemrograman Python.

---

## 1. Cara Kerja Memori pada Array Biasa dan Alasan Akses Indeks Berkecepatan $O(1)$

Secara mendasar, **array** adalah sekumpulan data yang disimpan secara **berjejer dan berurutan** di dalam memori komputer. Setiap data di dalam *array* memiliki nomor urut yang disebut **indeks**, dan penomoran indeks tersebut selalu dimulai dari angka **`0`**, bukan `1`. Sebagai gambaran, apabila terdapat lima buah data di dalam sebuah *array*, indeksnya dimulai dari `0` hingga `4`.

Untuk memahami mengapa struktur penyimpanan ini sangat cepat saat membaca data, materi sumber menggunakan analogi **deretan kamar kos** yang nomornya berurutan dan seluruh kamarnya memiliki ukuran yang sama. Isi di dalam masing-masing kamar merepresentasikan data yang disimpan. Karena letak kamar berurutan dan ukurannya seragam, komputer tidak perlu memeriksa kamar satu per satu dari awal untuk menemukan sebuah data.

> **Inti Konsep:** Karena elemen *array* disimpan berurutan dengan ukuran yang sama, komputer cukup **menghitung langsung** posisi data yang dituju berdasarkan indeksnya.

Sebagai contoh, jika kita ingin membuka kamar nomor 500, kita tidak perlu mengetuk pintu dari kamar 1 sampai dengan kamar 499 terlebih dahulu, melainkan dapat langsung menuju kamar nomor 500. Mekanisme perhitungan langsung inilah yang membuat operasi pengambilan data melalui indeks memiliki kompleksitas **$O(1)$**, karena sebanyak apa pun jumlah datanya, jumlah tahapan untuk mengakses indeks tertentu tetap sama.

Meskipun unggul dalam kecepatan akses, *array* biasa memiliki satu kelemahan mendasar: **ukurannya bersifat tetap**. Jumlah elemen yang dapat ditampung harus ditentukan sejak awal. Apabila sebuah *array* diibaratkan memiliki 5 kamar dan kelima kamar tersebut sudah terisi penuh oleh penghuni, ketika ada penghuni baru yang ingin masuk, tidak ada lagi ruang yang tersisa. Satu-satunya cara untuk menampungnya pada *array* biasa adalah dengan membuat *array* baru yang berukuran jauh lebih besar, lalu menyalin seluruh data lama ke *array* yang baru tersebut. Ketika jumlah datanya sudah sangat banyak, proses membuat ulang dan menyalin secara manual ini menjadi sangat merepotkan.

---

## 2. Dynamic Array: Fleksibilitas Kapasitas dan Konsep Amortized $O(1)$

Keterbatasan ukuran tetap pada *array* biasa melahirkan solusi bernama **dynamic array**, yaitu *array* yang mampu **menambah kapasitasnya secara otomatis** ketika ruang penyimpanan penuh. Dalam praktik pemrograman modern, struktur data ini tersedia secara bawaan di berbagai bahasa populer, antara lain **`list`** pada **Python**, **`ArrayList`** pada **Java**, dan **`vector`** pada **C++**.

Mekanisme kerja *dynamic array* dapat diamati melalui skenario kapasitas bertahap. Misalkan sebuah *dynamic array* memiliki **4 kapasitas** dan **3 di antaranya sudah terisi**, sehingga masih tersisa 1 slot kosong. Ketika slot terakhir tersebut terisi dan ada data baru lagi yang hendak ditambahkan di ujung, *dynamic array* secara otomatis membuat *array* baru yang kapasitasnya jauh lebih besar (umumnya dibuat **dua kali lipat** dari kapasitas sebelumnya), lalu menyalin seluruh data lama ke *array* baru tersebut.

Sekilas, proses menyalin seluruh data setiap kali kapasitas penuh tampak berat karena membutuhkan banyak tahapan sebesar **$O(n)$**. Namun, analisis efisiensi *dynamic array* melihat pola ini dalam jangka panjang:

* **Frekuensi Pemindahan Semakin Jarang**: Karena setiap kali penuh kapasitasnya selalu membesar, jarak antarproses penyalinan menjadi semakin panjang.
* **Analogi Pindah Kos**: Kondisi ini diibaratkan seperti pindah kos satu kali ke tempat kos kedua yang ukurannya jauh lebih besar; setelah pindah ke tempat yang lebih luas, kita tidak perlu repot pindah lagi dalam waktu dekat.
* **Rata-rata Tetap $O(1)$ (*Amortized $O(1)$*)**: Memang ada kalanya penambahan data di ujung memicu pemindahan banyak data ($O(n)$), tetapi hal itu tidak terjadi pada setiap penambahan. Jika dihitung secara rata-rata, operasi menambah data di ujung tetap dianggap memiliki kompleksitas **$O(1)$**, yang dikenal dengan istilah ***amortized $O(1)$***.

---

## 3. Mengapa Operasi di Depan dan Tengah Memakan Biaya $O(n)$

Setelah memahami kecepatan akses indeks dan efisiensi penambahan di ujung, pertanyaan awal pun terjawab: mengapa menyisipkan satu data di depan *array* justru sangat lambat? Jawabannya terletak pada aturan bahwa *array* harus selalu **berurutan dan rapat**, sehingga **tidak boleh ada ruang kosong di tengah-tengah**.

Apabila terdapat penghuni baru yang ingin ditempatkan di kamar paling depan, ruang tersebut tidak bisa langsung diisi begitu saja. Seluruh penghuni lama harus **bergeser ke belakang** satu per satu untuk memberikan tempat bagi penghuni baru tersebut. Jika di dalam *array* terdapat **1 juta data**, menyisipkan satu data di paling depan memaksa terjadinya **1 juta kali pergeseran**. Beban kerja yang berbanding lurus dengan jumlah data inilah yang membuat penyisipan di depan maupun di tengah memiliki kompleksitas **$O(n)$**.

Hal yang sama persis berlaku untuk operasi **menghapus data di bagian depan atau tengah**. Begitu penghuni di kamar paling depan keluar, ruang di depan tidak boleh dibiarkan kosong. Akibatnya, seluruh penghuni yang berada di belakang harus **bergeser ke depan** untuk mengisi kekosongan tersebut, yang lagi-lagi membutuhkan kompleksitas **$O(n)$**. Selain itu, **mencari nilai acak** di dalam *array* tanpa mengetahui indeksnya juga memerlukan pemeriksaan satu per satu sehingga berbiaya **$O(n)$**. Sebaliknya, menambah data di bagian **ujung belakang** menjadi operasi yang paling efisien karena tidak ada data lain yang perlu digeser.

---

## 4. Rangkuman Perbandingan Kompleksitas Operasi

Setiap operasi pada *array* dan *dynamic array* memiliki karakteristik jumlah tahapan yang berbeda bergantung pada posisi data yang diakses atau dimodifikasi. Tabel berikut merangkum kompleksitas Big-O dari operasi-operasi utama yang dibahas dalam materi sumber.

| Operasi pada Array / Dynamic Array | Kompleksitas Big-O | Penjelasan Mekanisme |
| :--- | :--- | :--- |
| **Mengambil data lewat indeks** | **$O(1)$** | Komputer langsung menghitung letak memori tanpa mengecek elemen lain. |
| **Menambah data di ujung** | **$O(1)$ rata-rata (*amortized $O(1)$*)** | Tidak perlu menggeser data; penyalinan $O(n)$ hanya sesekali saat kapasitas penuh. |
| **Menyisipkan data di depan / tengah** | **$O(n)$** | Memaksa seluruh elemen setelah posisi sisip bergeser ke belakang. |
| **Menghapus data di depan / tengah** | **$O(n)$** | Memaksa seluruh elemen setelah posisi hapus bergeser ke depan mengisi kekosongan. |
| **Mencari nilai acak** | **$O(n)$** | Harus memeriksa elemen satu per satu ketika posisi indeksnya tidak diketahui. |

---

## 5. Simulasi Visual Alur dan Perubahan Data pada Array

Diagram berikut menggambarkan dua mekanisme penting pada *array* dan *dynamic array*, yaitu ekspansi kapasitas otomatis saat ruang penuh dan pergeseran elemen ketika menyisipkan data di bagian depan.

### 5.1. Ekspansi Kapasitas Otomatis pada Dynamic Array

```mermaid
graph LR
    A["Kapasitas 4 Slot: [Andi, Budi, Cici, _]"] -->|"Tambah Doni (slot terakhir)"| B["Kapasitas Penuh: [Andi, Budi, Cici, Doni]"]
    B -->|"Tambah Eka -> buat array 2x lipat"| C["Salin Data Lama O(n) ke 8 Slot: [Andi, Budi, Cici, Doni, Eka, _, _, _]"]

    style B fill:#fff3cd,stroke:#ffc107,stroke-width:2px
    style C fill:#d4edda,stroke:#28a745,stroke-width:2px
```

### 5.2. Efek Pergeseran Elemen saat Menyisipkan Data di Depan ($O(n)$)

<div align="center">

```mermaid
graph TD
    Awal["Array Awal: [0: Andi | 1: Budi | 2: Cici | 3: Doni]"] -->|"Sisip 'Zaki' di indeks 0"| Geser["Geser semua elemen lama ke kanan satu per satu O(n)"]
    Geser --> Akhir["Hasil: [0: Zaki | 1: Andi | 2: Budi | 3: Cici | 4: Doni]"]

    style Geser fill:#f8d7da,stroke:#dc3545,stroke-width:2px
    style Akhir fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px
```

</div>

---

## 6. Ilustrasi Implementasi Program dalam Bahasa Python

Sebagaimana disebutkan dalam materi sumber, struktur **`list`** pada Python merupakan implementasi dari *dynamic array*. Kode-kode di bawah ini merupakan **ilustrasi terpisah** untuk mempraktikkan setiap jenis operasi dan melihat bagaimana perilaku masing-masing kompleksitas diterapkan dalam bahasa pemrograman Python.

### 6.1. Mengambil Data lewat Indeks ($O(1)$)

Ilustrasi berikut menunjukkan pengambilan isi "kamar" secara langsung menggunakan nomor indeksnya (dimulai dari `0`).

```python
kamar_kos = ["Andi", "Budi", "Cici", "Doni", "Eka"]

# Mengambil data langsung pada indeks ke-2 (kamar urutan ketiga)
penghuni = kamar_kos[2]
print("Penghuni indeks 2:", penghuni)
```

### 6.2. Menambah Data di Ujung (*Amortized $O(1)$*)

Ilustrasi berikut menggunakan metode `append()` untuk menambahkan elemen baru di bagian paling belakang `list` tanpa perlu menggeser elemen-elemen sebelumnya.

```python
kamar_kos = ["Andi", "Budi", "Cici"]

# Menambah data di ujung belakang
kamar_kos.append("Fajar")
print("Setelah tambah di ujung:", kamar_kos)
```

### 6.3. Menyisipkan Data di Depan ($O(n)$)

Ilustrasi berikut menggunakan metode `insert(0, ...)` untuk menempatkan elemen baru di indeks ke-0, yang menyebabkan seluruh elemen lama harus bergeser ke belakang.

```python
kamar_kos = ["Andi", "Budi", "Cici", "Doni"]

# Menyisipkan data di paling depan (indeks 0)
kamar_kos.insert(0, "Zaki")
print("Setelah sisip di depan:", kamar_kos)
```

### 6.4. Menghapus Data di Depan ($O(n)$)

Ilustrasi berikut menggunakan metode `pop(0)` untuk menghapus elemen di indeks ke-0, yang memaksa seluruh elemen di belakangnya bergeser maju mengisi kekosongan.

```python
kamar_kos = ["Zaki", "Andi", "Budi", "Cici", "Doni"]

# Menghapus data di paling depan (indeks 0)
keluar = kamar_kos.pop(0)
print("Penghuni keluar:", keluar)
print("Setelah hapus di depan:", kamar_kos)
```

### 6.5. Mencari Nilai Acak ($O(n)$)

Ilustrasi berikut menunjukkan pencarian sebuah nilai di dalam `list` ketika nomor indeksnya belum diketahui, sehingga pemeriksaan dilakukan satu per satu dari awal.

```python
kamar_kos = ["Andi", "Budi", "Cici", "Doni", "Eka"]
target = "Doni"

# Mencari posisi nilai secara berurutan satu per satu
posisi_ditemukan = -1
for indeks, nama in enumerate(kamar_kos):
    if nama == target:
        posisi_ditemukan = indeks
        break

print(f"Posisi '{target}':", posisi_ditemukan)
```

Dengan memahami perbedaan perilaku tiap operasi di atas, pengembang dapat memilih cara manipulasi `list` yang paling sesuai dengan kebutuhan efisiensi aplikasinya.

---

## 7. Poin Utama dan Jembatan ke Struktur Data Berikutnya

Pemilihan antara *array* dan *dynamic array* berpulang pada pola operasi yang paling sering dilakukan. Secara garis besar, berikut adalah kesimpulan utama dari materi ini:

* **Keunggulan Array**: Sangat andal untuk mengambil data melalui indeks karena berkecepatan $O(1)$.
* **Keunggulan Dynamic Array**: Memberikan fleksibilitas tinggi karena kapasitasnya bertambah otomatis (seperti `list` di Python), dengan penambahan di ujung yang rata-rata tetap $O(1)$.
* **Batasan yang Tetap Ada**: Baik *array* biasa maupun *dynamic array* sama-sama membutuhkan banyak tahapan ($O(n)$) ketika harus menyisipkan atau menghapus data di bagian depan maupun tengah.

Untuk mengatasi keterbatasan penyisipan di bagian depan yang lambat pada *array*, terdapat struktur data lain bernama ***linked list*** yang akan menjadi topik pembahasan pada materi selanjutnya.
