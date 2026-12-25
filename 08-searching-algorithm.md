# 8. Searching Algorithm

Mencari informasi spesifik di dalam sekumpulan data adalah aktivitas yang sangat sering dilakukan, baik dalam kehidupan sehari-hari maupun dalam pemrograman, mulai dari mencari kontak di ponsel, mencari kata di dalam kamus, hingga melakukan pencarian di laptop. Dokumen ini menguraikan konsep **algoritma pencarian (*searching algorithm*)** berdasarkan materi pembelajaran *08_searching_algorithm.mp4*, membahas dua pendekatan fundamental dari yang paling sederhana hingga yang paling efisien, yaitu **Linear Search** dan **Binary Search**, lengkap dengan cara kerja, analisis kompleksitas Big-O, panduan pemilihannya, serta contoh implementasi terpisah dalam bahasa pemrograman Python.

---

## 1. Mengapa Pencarian Data Membutuhkan Strategi yang Tepat

Meskipun tampak sederhana pada kumpulan data kecil, cara sebuah program mencari data akan sangat menentukan performanya ketika ukuran data bertambah besar. Materi sumber menekankan bahwa tidak semua metode pencarian bekerja dengan cara yang sama, dan perbedaan pendekatan tersebut berkaitan langsung dengan efisiensi tahapan yang dijelaskan dalam konsep Big-O.

Secara garis besar, terdapat dua strategi pencarian utama yang dibahas:

* **Linear Search**: Metode paling sederhana yang memeriksa data satu per satu secara berurutan dari bagian paling depan.
* **Binary Search**: Metode pencarian yang jauh lebih cepat dengan memangkas ruang pencarian, tetapi memiliki syarat mutlak bahwa data harus sudah dalam keadaan terurut.

Memahami mekanisme kerja masing-masing metode akan memperjelas mengapa pengurutan data (*sorting*) memiliki peran yang sangat krusial sebelum melakukan pencarian berskala besar.

---

## 2. Linear Search: Pendekatan Sederhana untuk Segala Kondisi Data

**Linear Search** bekerja dengan prinsip yang langsung dan mudah dipahami: program memeriksa setiap elemen data satu per satu mulai dari posisi paling awal hingga elemen yang dicari ditemukan atau seluruh data selesai diperiksa. Keunggulan utama metode ini adalah sifatnya yang fleksibel karena dapat diterapkan pada data apa saja, baik yang sudah terurut maupun yang masih acak.

### 2.1. Mekanisme dan Penelusuran Contoh Kasus

Untuk memahami alur kerjanya, materi sumber menggunakan contoh deretan angka acak `5, 2, 4, 1, 3` dengan target pencarian angka **`3`**:

1. **Langkah 1**: Periksa elemen pertama yaitu `5`, bukan angka yang dicari, lanjut ke elemen berikutnya.
2. **Langkah 2**: Periksa elemen kedua yaitu `2`, masih bukan, lanjut lagi.
3. **Langkah 3**: Periksa elemen ketiga yaitu `4`, tetap bukan.
4. **Langkah 4**: Periksa elemen keempat yaitu `1`, belum ketemu.
5. **Langkah 5**: Periksa elemen terakhir yaitu `3`, target ditemukan.

Pada skenario tersebut, Linear Search membutuhkan **5 kali pengecekan** karena angka `3` kebetulan berada di posisi paling belakang.

### 2.2. Keterbatasan Skalabilitas

Karena harus memeriksa data satu demi satu, kompleksitas waktu Linear Search adalah **$O(n)$**. Artinya, jumlah tahapan maksimal yang dilakukan berbanding lurus dengan jumlah datanya. Apabila volume data membengkak hingga **1 juta data**, maka dalam kondisi terburuk (ketika data berada di ujung akhir atau tidak ada), algoritma ini bisa memakan hingga **1 juta kali tahapan** pengecekan, sehingga menjadi lambat untuk dataset besar.

Setelah melihat keterbatasan pencarian berurutan tersebut, muncul kebutuhan akan pendekatan yang mampu memangkas jumlah pengecekan secara signifikan ketika ukuran data membesar.

---

## 3. Binary Search: Kecepatan Logaritmik dengan Syarat Data Terurut

Berbeda dengan Linear Search yang menelusuri data dari awal, **Binary Search** mampu bekerja jauh lebih cepat karena pada setiap langkahnya ia langsung membuang setengah bagian data yang tidak relevan. Namun, efisiensi tinggi ini hanya dapat berjalan dengan **satu syarat wajib**: data harus sudah dalam keadaan **berurutan**.

### 3.1. Mekanisme dan Penelusuran Contoh Kasus

Menggunakan angka yang sama dari contoh sebelumnya setelah diurutkan (*sorting*), yaitu `1, 2, 3, 4, 5`, materi sumber mendemonstrasikan pencarian target angka **`5`**:

1. **Langkah 1**: Cari angka tengah dari daftar `[1, 2, 3, 4, 5]`, yaitu **`3`**. Bandingkan dengan target (`5`). Karena `3` lebih kecil daripada `5`, target pasti berada di bagian sebelah kanan. Seluruh bagian sebelah kiri termasuk angka `3` langsung dibuang.
2. **Langkah 2**: Sisa data sekarang adalah `[4, 5]`. Ulangi cara yang sama dengan mengambil nilai tengahnya, yaitu **`4`**. Bandingkan kembali dengan target (`5`): karena `4` masih lebih kecil daripada `5`, fokus pencarian diarahkan ke sebelah kanan.
3. **Langkah 3**: Sisa data tinggal **`5`**. Periksa apakah nilai ini sama dengan target (`5`). Karena sama, target berhasil ditemukan.

Dengan mekanisme tersebut, Binary Search hanya membutuhkan sekitar **3 kali pengecekan**, jauh lebih sedikit dibandingkan 5 kali pengecekan pada kasus terburuk Linear Search untuk jumlah data yang sama.

### 3.2. Mengapa Data Wajib Terurut dan Dampaknya pada Skala Besar

Syarat data harus terurut bukanlah aturan yang dibuat-buat. Jika data masih berantakan, posisi angka besar dan angka kecil tersebar secara acak sehingga algoritma tidak mungkin menentukan apakah target yang dicari berada di setengah bagian kiri atau setengah bagian kanan. Ketergantungan inilah yang menjadi salah satu alasan utama mengapa algoritma *sorting* sangat penting dalam pengolahan data.

Ketika syarat keterurutan terpenuhi, Binary Search memiliki kompleksitas **$O(\log n)$**. Pada skala **1 juta data**, Binary Search hanya membutuhkan sekitar **20 kali tahapan** untuk menemukan target, menjadikannya pilihan utama untuk pencarian data dalam jumlah besar.

Perbedaan mekanisme dan syarat keterurutan antara kedua metode ini menjadi dasar utama dalam menentukan algoritma mana yang paling tepat untuk suatu kondisi data.

---

## 4. Perbandingan Linear Search vs. Binary Search dan Panduan Pemilihan

Pemilihan antara Linear Search dan Binary Search bergantung pada kondisi data yang tersedia serta skala volumenya. Tabel berikut merangkum perbedaan karakteristik kedua algoritma berdasarkan materi sumber.

| Aspek Perbandingan | Linear Search | Binary Search |
| :--- | :--- | :--- |
| **Cara Kerja** | Mengecek data satu per satu dari depan | Memeriksa nilai tengah dan membuang setengah bagian yang tidak sesuai |
| **Syarat Kondisi Data** | Bebas (bisa digunakan pada data acak maupun terurut) | Wajib sudah dalam keadaan **terurut** |
| **Kompleksitas Big-O** | $O(n)$ (Linear) | $O(\log n)$ (Logaritmik) |
| **Contoh 5 Data (Kasus Terburuk)** | 5 kali pengecekan | Sekitar 3 kali pengecekan |
| **Skala 1 Juta Data (Kasus Terburuk)** | Hingga 1 juta kali tahapan | Sekitar 20 kali tahapan |
| **Kelebihan Utama** | Simpel dan fleksibel untuk segala kondisi data | Sangat cepat untuk dataset berukuran besar |

> **Panduan Singkat Pemilihan Algoritma:** Gunakan **Linear Search** apabila data belum terurut. Sebaliknya, apabila data sudah terurut dan berjumlah banyak, gunakan **Binary Search** untuk mendapatkan kecepatan pencarian yang jauh lebih optimal.

---

## 5. Simulasi Visual Alur Linear Search vs. Binary Search

Diagram berikut membandingkan alur pengecekan berurutan pada **Linear Search** terhadap pemangkasan setengah ruang pencarian pada **Binary Search**.

### 5.1. Alur Linear Search (Mencari `3` pada `[5, 2, 4, 1, 3]`)

```mermaid
graph LR
    L1["1. Cek 5 (Bukan)"] --> L2["2. Cek 2 (Bukan)"]
    L2 --> L3["3. Cek 4 (Bukan)"]
    L3 --> L4["4. Cek 1 (Bukan)"]
    L4 --> L5["5. Cek 3 (Ketemu!)"]

    style L5 fill:#28a745,stroke:#1e7e34,color:#fff,stroke-width:2px
```

### 5.2. Alur Binary Search (Mencari `5` pada `[1, 2, 3, 4, 5]`)

<div align="center">

```mermaid
graph TD
    B1["1. Cek Tengah [1,2,3,4,5] -> 3"] -->|"5 > 3: buang kiri [1,2,3]"| B2["2. Cek Tengah [4,5] -> 4"]
    B2 -->|"5 > 4: fokus kanan"| B3["3. Cek Sisa [5] -> Ketemu 5!"]

    style B1 fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px
    style B2 fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px
    style B3 fill:#28a745,stroke:#1e7e34,color:#fff,stroke-width:2px
```

</div>

---

## 6. Ilustrasi Implementasi Program dalam Bahasa Python

Bagian ini menyajikan contoh program ilustratif dalam bahasa pemrograman Python untuk mempraktikkan kedua algoritma pencarian yang dibahas pada materi sumber. Setiap contoh dipisahkan berdasarkan jenis algoritmanya dan menggunakan skenario data yang sama dengan video sumber agar alur kerjanya mudah diikuti.

### 6.1. Contoh Linear Search

Implementasi berikut memeriksa setiap elemen daftar secara berurutan dari indeks paling depan untuk mencari angka `3` pada daftar acak `[5, 2, 4, 1, 3]`.

```python
def linear_search(data, target):
    for indeks, nilai in enumerate(data):
        if nilai == target:
            return indeks  # Target ditemukan pada indeks ini
    return -1  # Target tidak ditemukan


# Contoh penggunaan sesuai kasus pada materi sumber
angka_acak = [5, 2, 4, 1, 3]
target = 3

hasil = linear_search(angka_acak, target)
print(f"Linear Search -> Angka {target} ditemukan pada indeks ke-{hasil}")
```

### 6.2. Contoh Binary Search

Implementasi berikut mencari angka `5` pada daftar yang sudah terurut `[1, 2, 3, 4, 5]` dengan terus membagi dua ruang pencarian berdasarkan perbandingan nilai tengah terhadap target.

```python
def binary_search(data_terurut, target):
    kiri = 0
    kanan = len(data_terurut) - 1

    while kiri <= kanan:
        tengah = (kiri + kanan) // 2
        if data_terurut[tengah] == target:
            return tengah  # Target ditemukan pada indeks ini
        elif data_terurut[tengah] < target:
            kiri = tengah + 1  # Buang bagian kiri, fokus ke sebelah kanan
        else:
            kanan = tengah - 1  # Buang bagian kanan, fokus ke sebelah kiri

    return -1  # Target tidak ditemukan


# Contoh penggunaan sesuai kasus pada materi sumber
angka_urut = [1, 2, 3, 4, 5]
target = 5

hasil = binary_search(angka_urut, target)
print(f"Binary Search -> Angka {target} ditemukan pada indeks ke-{hasil}")
```
