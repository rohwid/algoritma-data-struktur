# 6. Sorting Sederhana

Saat berbelanja di platform daring (*online*), fitur untuk mengurutkan produk dari harga terendah hingga harga tertinggi mampu menyusun ribuan daftar barang hanya dalam satu klik. Proses penyusunan urutan seperti ini disebut **sorting** atau pengurutan data. Dokumen ini menguraikan konsep dasar *sorting* berdasarkan materi *06_sorting_sederhana.mp4*, mencakup urgensi pengurutan data, mekanisme kerja tiga algoritma *sorting* dasar (**Bubble Sort**, **Selection Sort**, dan **Insertion Sort**), analisis kompleksitas serta perbandingan jumlah operasinya, hingga contoh implementasi terpisah dalam bahasa pemrograman Python.

---

## 1. Mengapa Data Perlu Diurutkan: Konsep Dasar Sorting

Secara sederhana, *sorting* adalah proses menyusun sekumpulan data acak ke dalam urutan tertentu, misalnya dari nilai terkecil hingga nilai terbesar. Sebagai gambaran, apabila kita memiliki deretan angka `5, 2, 4, 1, 3` dan mengurutkannya dari yang terkecil, hasil akhirnya akan menjadi `1, 2, 3, 4, 5`.

Pengurutan data bukan sekadar persoalan kerapian visual, melainkan fondasi penting agar sistem dapat memproses informasi secara efisien. Materi sumber menekankan dua alasan utama mengapa data perlu diurutkan, di samping satu catatan praktis bagi pengembang:

* **Kemudahan Pembacaan**: Data yang sudah tersusun rapi jauh lebih mudah dipahami dan dievaluasi oleh pengguna maupun sistem dibandingkan data yang masih acak.
* **Prasyarat Algoritma Pencarian Cepat**: Data yang telah terurut memungkinkan pencarian dilakukan jauh lebih cepat menggunakan algoritma tertentu, salah satunya *binary search*, yang mensyaratkan kondisi data sudah harus berurutan sebelum pencarian dimulai.
* **Ketersediaan Fitur Bawaan**: Dalam praktik pemrograman sehari-hari, sebagian besar bahasa pemrograman sebenarnya sudah menyediakan fungsi *sort* bawaan, sehingga pengembang tidak selalu harus menulis ulang logika pengurutan dari awal, meskipun memahami cara kerjanya tetap krusial untuk menilai efisiensi kode.

Setelah memahami mengapa pengurutan diperlukan, langkah selanjutnya adalah membedah bagaimana komputer menyusun data tersebut melalui tiga algoritma *sorting* dasar yang paling sering dipelajari.

---

## 2. Tiga Algoritma Sorting Sederhana dan Cara Kerjanya

Meskipun tujuan akhirnya sama, yaitu menghasilkan data yang terurut, **Bubble Sort**, **Selection Sort**, dan **Insertion Sort** memiliki pendekatan mekanis yang berbeda dalam membandingkan serta memindahkan posisi elemen. Berikut penjabaran cara kerja ketiganya menggunakan himpunan data awal `5, 2, 4, 1, 3`.

### 2.1. Bubble Sort: Mendorong Nilai Terbesar ke Posisi Ujung

**Bubble Sort** bekerja dengan cara membandingkan dua nilai yang letaknya saling bersebelahan. Apabila angka di sebelah kiri bernilai lebih besar daripada angka di sebelah kanan, kedua posisi tersebut akan ditukar.

Pada deretan angka `5, 2, 4, 1, 3`, proses dimulai dengan membandingkan `5` dan `2`. Karena `5` lebih besar dari `2`, posisinya langsung ditukar. Perbandingan berpasangan ini terus berlanjut ke kanan hingga angka `5`, sebagai nilai terbesar pada putaran tersebut, berada di posisi paling kanan. Penamaan *Bubble Sort* sendiri berasal dari perilaku angka terbesar yang seolah-olah naik ke permukaan, layaknya gelembung di dalam air. Setelah angka terbesar menempati ujung kanan, proses yang sama diulang kembali pada sisa data sampai seluruh angka tersusun di posisi yang tepat.

### 2.2. Selection Sort: Memilih Nilai Terkecil ke Posisi Depan

Berbeda dengan Bubble Sort yang langsung menukar angka bersebelahan, **Selection Sort** berfokus mencari nilai terkecil terlebih dahulu sebelum melakukan pertukaran. Prinsipnya dapat diibaratkan seperti menyusun barisan dengan mencari orang yang paling pendek untuk ditempatkan di barisan paling depan.

Jika diterapkan pada deretan `5, 2, 4, 1, 3`, algoritma akan menelusuri data untuk menemukan angka terkecil, yaitu `1`. Setelah `1` ditemukan, posisinya ditukar dengan angka yang berada di urutan paling depan (`5`). Pada putaran berikutnya, pencarian nilai terkecil dilakukan kembali hanya pada sisa elemen yang belum terurut, lalu ditukar ke posisi depan berikutnya hingga seluruh deretan data terurut sempurna.

### 2.3. Insertion Sort: Menyisipkan Elemen ke Bagian yang Sudah Terurut

**Insertion Sort** bekerja layaknya seseorang yang sedang mengurutkan kartu remi di tangan: mengambil satu kartu baru, lalu menyisipkannya ke posisi yang tepat di antara deretan kartu yang sudah terurut sebelumnya.

Pada contoh data `5, 2, 4, 1, 3`, angka pertama (`5`) dianggap sudah berada pada posisi yang benar sebagai bagian awal yang terurut. Selanjutnya, algoritma mengambil angka `2`; karena `2` lebih kecil daripada `5`, maka `5` harus digeser ke sebelah kanan agar `2` dapat menempati posisi di depannya. Berikutnya diambil angka `4`; karena `4` lebih kecil daripada `5` tetapi lebih besar daripada `2`, angka `4` langsung disisipkan di antara `2` dan `5`. Pola pengambilan, pergeseran, dan penyisipan ini terus diulang hingga semua angka tersusun rapi.

Perbedaan mekanisme penukaran (*swap*) dan pergeseran (*shift*) pada ketiga algoritma di atas berdampak langsung pada efisiensi langkahnya ketika diuji pada data yang sama maupun saat volume data membesar.

---

## 3. Kompleksitas $O(n^2)$ dan Perbandingan Efisiensi Operasi

Jika diamati secara struktural, Bubble Sort, Selection Sort, dan Insertion Sort memiliki pola eksekusi yang serupa, yakni menggunakan perulangan di dalam perulangan (*loop* di dalam *loop*). Akibat pola tersebut, dalam kondisi terburuk (*worst case*), ketiga algoritma ini memiliki kompleksitas waktu **$O(n^2)$**.

> **Dampak Skala $O(n^2)$:** Apabila jumlah data bertambah **10 kali lipat**, jumlah tahapan pemrosesannya dapat meningkat hingga sekitar **100 kali lipat**. Pada data yang sedikit perbedaan ini mungkin tidak terasa, namun ketika jumlah datanya sudah besar, waktu eksekusinya akan menjadi sangat lama.

Meskipun ketiganya sama-sama berada pada kelas kompleksitas $O(n^2)$ dalam kondisi terburuk, jumlah operasi spesifik yang terjadi saat mengurutkan data `5, 2, 4, 1, 3` menunjukkan karakteristik yang berbeda. Tabel berikut merangkum perbandingan estimasi operasi dari materi sumber:

| Algoritma | Pendekatan Utama | Perkiraan Jumlah Perbandingan (`5, 2, 4, 1, 3`) | Jumlah Tukar / Geser (`5, 2, 4, 1, 3`) | Kompleksitas Kondisi Terburuk |
| :--- | :--- | :--- | :--- | :--- |
| **Bubble Sort** | Bandingkan bersebelahan dan tukar | Sekitar 9–10 kali | Sekitar 7 kali tukar | $O(n^2)$ |
| **Selection Sort** | Cari nilai terkecil lalu tukar ke depan | Sekitar 9–10 kali | Sekitar 3 kali tukar | $O(n^2)$ |
| **Insertion Sort** | Ambil elemen lalu sisipkan ke posisi tepat | Sekitar 9–10 kali | 7 kali geser | $O(n^2)$ |

Dari perbandingan tersebut, tampak bahwa Selection Sort melakukan jumlah pertukaran yang paling sedikit (sekitar 3 kali tukar) dibandingkan Bubble Sort (sekitar 7 kali tukar) pada contoh yang sama. Sementara itu, materi sumber memberikan catatan khusus bahwa **Insertion Sort** dapat berjalan lebih cepat apabila kondisi data awalnya sudah **hampir urut**. Meskipun demikian, untuk kebutuhan pengurutan data berjumlah besar, ketiga algoritma dasar ini kurang efisien dan memerlukan pendekatan algoritma *sorting* yang lebih efisien yang dibahas pada materi berikutnya.

---

## 4. Simulasi Visual Alur Perubahan Data pada Sorting Sederhana

Diagram berikut menggambarkan alur perubahan posisi angka pada data awal `5, 2, 4, 1, 3` untuk **Bubble Sort**, **Selection Sort**, dan **Insertion Sort**.

### 4.1. Putaran Pertama Bubble Sort (Mendorong `5` ke Ujung Kanan)

```mermaid
graph LR
    B0["[5, 2, 4, 1, 3]"] -->|"5 > 2, tukar"| B1["[2, 5, 4, 1, 3]"]
    B1 -->|"5 > 4, tukar"| B2["[2, 4, 5, 1, 3]"]
    B2 -->|"5 > 1, tukar"| B3["[2, 4, 1, 5, 3]"]
    B3 -->|"5 > 3, tukar"| B4["[2, 4, 1, 3, 5]"]

    style B4 fill:#d4edda,stroke:#28a745,stroke-width:2px
```

### 4.2. Langkah Awal Selection Sort vs. Insertion Sort

<div align="center">

```mermaid
graph TD
    Init["Data Awal: [5, 2, 4, 1, 3]"] --> Sel["Selection Sort: Cari terkecil (1), tukar ke depan"]
    Sel --> SelRes["Hasil putaran 1: [1, 2, 4, 5, 3]"]
    Init --> Ins["Insertion Sort: Ambil (2), geser (5) ke kanan"]
    Ins --> InsRes["Sisip (2) di depan: [2, 5, 4, 1, 3]"]

    style SelRes fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px
    style InsRes fill:#fff3cd,stroke:#ffc107,stroke-width:2px
```

</div>

---

## 5. Ilustrasi Implementasi Program dalam Bahasa Python

Bagian ini menyajikan contoh program ilustratif dalam bahasa pemrograman Python untuk mempraktikkan cara kerja Bubble Sort, Selection Sort, dan Insertion Sort secara terpisah menggunakan contoh data `[5, 2, 4, 1, 3]` dari materi sumber.

### 5.1. Contoh Program Bubble Sort

Implementasi berikut membandingkan pasangan elemen yang bersebelahan dari kiri ke kanan pada setiap putaran, lalu menukar posisinya apabila elemen kiri lebih besar daripada elemen kanan sehingga nilai terbesar terdorong ke ujung kanan.

```python
def bubble_sort(data):
    n = len(data)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data

angka = [5, 2, 4, 1, 3]
print("Hasil Bubble Sort:", bubble_sort(angka.copy()))
```

### 5.2. Contoh Program Selection Sort

Implementasi berikut mencari indeks dari nilai terkecil pada bagian daftar yang belum terurut, kemudian menukarnya dengan elemen paling depan pada putaran tersebut.

```python
def selection_sort(data):
    n = len(data)
    for i in range(n - 1):
        indeks_terkecil = i
        for j in range(i + 1, n):
            if data[j] < data[indeks_terkecil]:
                indeks_terkecil = j
        data[i], data[indeks_terkecil] = data[indeks_terkecil], data[i]
    return data

angka = [5, 2, 4, 1, 3]
print("Hasil Selection Sort:", selection_sort(angka.copy()))
```

### 5.3. Contoh Program Insertion Sort

Implementasi berikut mengambil satu elemen secara berurutan mulai dari elemen kedua, menggeser elemen-elemen yang lebih besar di bagian kiri ke arah kanan, lalu menyisipkan elemen tersebut pada posisi yang tepat.

```python
def insertion_sort(data):
    for i in range(1, len(data)):
        kartu_aktif = data[i]
        j = i - 1
        while j >= 0 and data[j] > kartu_aktif:
            data[j + 1] = data[j]  # Geser elemen lebih besar ke kanan
            j -= 1
        data[j + 1] = kartu_aktif  # Sisipkan pada posisi yang tepat
    return data

angka = [5, 2, 4, 1, 3]
print("Hasil Insertion Sort:", insertion_sort(angka.copy()))
```
