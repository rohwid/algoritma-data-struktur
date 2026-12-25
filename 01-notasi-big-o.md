# 1. Notasi Big-O

Sebuah aplikasi sering kali berjalan sangat lancar ketika masih menangani sedikit data, tetapi tiba-tiba melambat drastis saat volume data membengkak, padahal tidak ada satu baris kode pun yang diubah. Fenomena ini terjadi karena cara kode memproses data memiliki pola pertumbuhan tahapan yang berbeda-beda. Dokumen ini menguraikan konsep **Notasi Big-O** sebagai alat analisis efisiensi algoritma berdasarkan materi pembelajaran *01_big-o.mp4*, mulai dari prinsip dasarnya, empat jenis kompleksitas yang paling sering ditemui, perbandingan skalanya pada jutaan data, hingga contoh implementasi terpisah dalam bahasa pemrograman Python.

---

## 1. Mengapa Aplikasi Melambat Saat Data Membesar: Memahami Hakikat Big-O

Dalam pemrograman dan pembelajaran algoritma, jumlah data yang diproses biasanya dilambangkan dengan huruf $N$. **Notasi Big-O** hadir untuk menjelaskan seberapa banyak tahapan yang harus dilakukan oleh sebuah algoritma untuk memproses $N$ data tersebut. Dengan memahami pola pertumbuhan tahapan ini, seorang pengembang dapat memprediksi mengapa kode yang sama bisa memiliki performa yang sangat berbeda ketika skala datanya berubah.

Hal paling mendasar yang perlu diluruskan adalah bahwa Big-O **bukan** alat untuk menghitung atau mengukur seberapa lama (dalam satuan waktu) sebuah kode berjalan. Sebaliknya, Big-O berfokus murni pada **jumlah tahapan pemrosesan data** yang diperlukan seiring bertambahnya nilai $N$.

> **Inti Konsep:** Notasi Big-O mengukur pertumbuhan **jumlah tahapan** pemrosesan terhadap jumlah data ($N$), bukan mengukur seberapa lama kode berjalan.

Pemahaman mengenai cara menghitung tahapan ini menjadi fondasi sebelum kita membandingkan berbagai pola efisiensi algoritma yang paling sering muncul di dunia nyata.

---

## 2. Empat Kompleksitas Big-O Utama dan Cara Kerjanya

Meskipun terdapat banyak jenis notasi Big-O, materi sumber menekankan empat kategori utama yang paling sering dijumpai dalam pengembangan perangkat lunak maupun wawancara teknis, yaitu $O(1)$, $O(\log n)$, $O(n)$, dan $O(n^2)$. Keempatnya memiliki karakteristik pertumbuhan tahapan yang sangat kontras ketika jumlah data meningkat.

### 2.1. $O(1)$: Kompleksitas Konstan

Kompleksitas **$O(1)$** atau **konstan** berarti bahwa sedikit atau banyaknya data yang diproses, jumlah tahapannya akan tetap sama. Angka `1` pada notasi ini bukan berarti jumlah tahapannya harus tepat satu langkah, melainkan menegaskan bahwa jumlah tahapan tersebut bersifat tetap dan tidak terpengaruh oleh pertambahan jumlah data ($N$).

Sebagai analogi di dunia nyata, bayangkan sebuah deretan loker yang sudah memiliki nomor masing-masing. Untuk mengambil barang di nomor loker tertentu, seseorang dapat langsung menuju dan membuka nomor loker yang dituju tersebut. Tidak peduli apakah jumlah total lokernya hanya ada 10 atau mencapai 1 juta sekalipun, cara dan jumlah tahapan untuk mengambil barangnya tetap sama karena tujuannya sudah langsung diketahui.

### 2.2. $O(\log n)$: Kompleksitas Logaritmik

Kompleksitas **$O(\log n)$** atau **logaritmik** bekerja dengan cara memangkas jumlah data yang perlu diperiksa menjadi setengahnya pada setiap langkah. Namun, efisiensi tinggi ini memiliki **satu syarat wajib**: data yang diproses harus sudah berada dalam keadaan **berurutan**.

Jika kita kembali pada analogi tumpukan kartu nama, kali ini kartu-kartu tersebut sudah diurutkan berdasarkan abjad. Untuk mencari nama `"Joko"`, kita tidak perlu mengecek dari kartu pertama hingga terakhir, melainkan cukup membuka bagian tengah tumpukan terlebih dahulu. Jika di bagian tengah tertulis nama `"Maya"`, kita langsung mengetahui bahwa `"Joko"` pasti berada di setengah bagian depan, sehingga setengah bagian belakang dapat langsung dibuang. Langkah pembagian dua ini, yang dikenal sebagai metode *binary search*, terus diulang hingga nama `"Joko"` ditemukan.

Dengan mekanisme pembagian ruang pencarian tersebut, jumlah pengecekan menjadi jauh lebih kecil:
* Untuk **10 kartu**, pencarian membutuhkan maksimal hanya **4 kali cek**.
* Untuk **1 juta kartu**, pencarian hanya membutuhkan maksimal sekitar **20 kali cek**.

### 2.3. $O(n)$: Kompleksitas Linear

Kompleksitas **$O(n)$** atau **linear** berarti jumlah tahapan pemrosesan berjalan berbanding lurus mengikuti jumlah datanya. Semakin banyak data yang harus ditangani, semakin banyak pula tahapan yang harus dilalui secara proporsional.

Analogi yang menggambarkan kondisi ini adalah mencari nama `"Joko"` di dalam tumpukan kartu nama yang masih **acak** dan tidak berurutan. Karena posisinya tidak bisa ditebak, pencarian harus dilakukan satu per satu mulai dari kartu pertama sampai kartu terakhir. Jika beruntung, nama `"Joko"` mungkin berada di awal tumpukan, tetapi pada skenario terburuk ketika nama tersebut berada di posisi paling akhir, seluruh kartu harus diperiksa.

Akibatnya, batas maksimal pengecekan selalu sama dengan jumlah datanya:
* Untuk **10 kartu**, maksimal dibutuhkan **10 kali cek**.
* Untuk **1 juta kartu**, maksimal dibutuhkan hingga **1 juta kali cek**.

### 2.4. $O(n^2)$: Kompleksitas Kuadratik

Kompleksitas **$O(n^2)$** atau **kuadratik** merupakan jenis kompleksitas yang paling perlu diwaspadai karena jumlah tahapannya meningkat secara kuadratik sesuai jumlah datanya. Penambahan data dalam jumlah kecil saja sudah dapat melipatgandakan beban kerja secara drastis.

Sebagai ilustrasi, bayangkan seseorang memegang 10 kartu di tangan kiri dan 10 kartu di tangan kanan, lalu ingin mencari kartu mana saja yang sama di antara kedua tangan tersebut. Untuk melakukannya, satu kartu di tangan kiri harus dibandingkan satu per satu dengan seluruh 10 kartu di tangan kanan. Dengan 10 kartu di masing-masing sisi, total proses perbandingannya mencapai $10 \times 10 = 100$ tahapan. Apabila jumlah datanya sudah mencapai jutaan, jumlah perbandingan yang terjadi menjadi luar biasa besar dan dapat memakan waktu sangat lama hingga terasa seolah tidak kunjung selesai.

Perbedaan sifat pertumbuhan keempat kompleksitas di atas akan terlihat jauh lebih mencolok ketika dihadapkan pada skenario skala data besar.

---

## 3. Dampak Pertumbuhan Data: Perbandingan Satu Juta Data

Untuk melihat seberapa jauh kesenjangan performa antar algoritma, materi sumber membandingkan estimasi jumlah langkah yang diperlukan ketika jumlah data mencapai **$N = 1.000.000$** (satu juta data). Perbandingan ini memperlihatkan mengapa pemilihan algoritma yang tepat sangat menentukan apakah sebuah sistem tetap responsif atau justru lumpuh saat data membesar.

| Jenis Big-O | Nama Kompleksitas | Sifat Pertumbuhan | Estimasi Langkah ($N = 1.000.000$) |
| :--- | :--- | :--- | :--- |
| **$O(1)$** | Konstan | Tetap, tidak bergantung pada jumlah data | **1 langkah** |
| **$O(\log n)$** | Logaritmik | Memangkas setengah data tiap langkah (data harus terurut) | **Sekitar 20 langkah** |
| **$O(n)$** | Linear | Mengikuti pertambahan jumlah data secara langsung | **1 juta langkah** |
| **$O(n^2)$** | Kuadratik | Meningkat secara kuadratik terhadap jumlah data | **1 triliun langkah** |

Dari perbandingan tersebut, tampak jelas bahwa selisih antara $O(\log n)$ yang hanya memerlukan sekitar 20 langkah dengan $O(n^2)$ yang melonjak hingga 1 triliun langkah sangatlah ekstrem. Di sinilah peran penting analisis kompleksitas sebelum mengimplementasikan logika ke dalam kode program yang sesungguhnya.

---

## 4. Simulasi Visual Perbandingan Pertumbuhan Big-O

Diagram berikut memvisualisasikan perbedaan lonjakan jumlah tahapan keempat kompleksitas Big-O ketika volume data mencapai satu juta ($N = 1.000.000$), serta alur perbedaan pencarian logaritmik dan linear.

### 4.1. Perbandingan Jumlah Tahapan pada $N = 1.000.000$

<div align="center">

```mermaid
graph LR
    N["Input Data: N = 1.000.000"] --> O1["O(1) Konstan: 1 langkah"]
    N --> Olog["O(log n) Logaritmik: ~20 langkah"]
    N --> On["O(n) Linear: 1 juta langkah"]
    N --> On2["O(n^2) Kuadratik: 1 triliun langkah"]

    style O1 fill:#d4edda,stroke:#28a745,stroke-width:2px
    style Olog fill:#d1ecf1,stroke:#17a2b8,stroke-width:2px
    style On fill:#fff3cd,stroke:#ffc107,stroke-width:2px
    style On2 fill:#f8d7da,stroke:#dc3545,stroke-width:2px
```

</div>

### 4.2. Alur Pemangkasan $O(\log n)$ vs. Penelusuran $O(n)$

<div align="center">

```mermaid
graph TD
    Start["Cari Nama 'Joko'"] --> Kondisi{"Apakah kartu sudah terurut?"}
    Kondisi -->|"Ya (O(log n))"| Mid["Buka bagian tengah ('Maya')"]
    Mid -->|"Joko < Maya"| Cut["Buang setengah bagian belakang, ulangi"]
    Kondisi -->|"Tidak / Acak (O(n))"| Seq["Cek satu per satu dari kartu pertama"]
    Seq --> Worst["Skenario terburuk: cek seluruh kartu"]

    style Cut fill:#d4edda,stroke:#28a745,stroke-width:2px
    style Worst fill:#f8d7da,stroke:#dc3545,stroke-width:2px
```

</div>

---

## 5. Ilustrasi Implementasi Program dalam Bahasa Python

Bagian ini menyajikan contoh program ilustratif dalam bahasa pemrograman Python untuk mempraktikkan keempat konsep Big-O yang dibahas pada materi sumber. Setiap contoh dipisahkan berdasarkan jenis kompleksitasnya agar pola kerja masing-masing algoritma dapat diamati secara jelas.

### 5.1. Contoh $O(1)$: Konstan

Implementasi berikut meniru analogi loker bernomor. Program mengakses elemen di dalam daftar secara langsung menggunakan nomor indeksnya tanpa harus menelusuri isi loker lainnya.

```python
def ambil_loker(daftar_loker, nomor_loker):
    return daftar_loker[nomor_loker]

loker = ["Buku", "Tas", "Sepatu", "Jaket", "Topi"]
print("Isi loker nomor 2:", ambil_loker(loker, 2))
```

### 5.2. Contoh $O(\log n)$: Logaritmik

Implementasi berikut menerapkan pencarian pada daftar nama yang **sudah terurut** sesuai abjad. Pada setiap iterasi, program memeriksa elemen di posisi tengah dan membuang setengah bagian daftar yang tidak relevan hingga target ditemukan.

```python
def cari_nama_terurut(nama_terurut, target):
    kiri = 0
    kanan = len(nama_terurut) - 1

    while kiri <= kanan:
        tengah = (kiri + kanan) // 2
        if nama_terurut[tengah] == target:
            return tengah  # Ditemukan
        elif nama_terurut[tengah] < target:
            kiri = tengah + 1  # Buang setengah bagian kiri
        else:
            kanan = tengah - 1  # Buang setengah bagian kanan

    return -1  # Tidak ditemukan

nama_urut = ["Ani", "Budi", "Joko", "Maya", "Rina", "Siti", "Tono"]
print("Posisi 'Joko' (urut):", cari_nama_terurut(nama_urut, "Joko"))
```

### 5.3. Contoh $O(n)$: Linear

Implementasi berikut menggambarkan pencarian nama yang masih acak. Program memeriksa elemen satu per satu dari awal daftar hingga target ditemukan atau seluruh daftar selesai diperiksa.

```python
def cari_nama_acak(nama_acak, target):
    for indeks, nama in enumerate(nama_acak):
        if nama == target:
            return indeks
    return -1

nama_acak = ["Budi", "Ani", "Joko", "Siti", "Maya"]
print("Posisi 'Joko' (acak):", cari_nama_acak(nama_acak, "Joko"))
```

### 5.4. Contoh $O(n^2)$: Kuadratik

Implementasi berikut membandingkan setiap nama dalam kartu di tangan kiri dengan seluruh nama dalam kartu di tangan kanan menggunakan perulangan bersarang (*nested loop*), sehingga total perbandingannya merupakan hasil kali jumlah elemen dari kedua daftar.

```python
def cari_nama_sama(nama_kiri, nama_kanan):
    nama_cocok = []
    for n_kiri in nama_kiri:
        for n_kanan in nama_kanan:
            if n_kiri == n_kanan:
                nama_cocok.append(n_kiri)
    return nama_cocok

tangan_kiri = ["Andi", "Cici", "Fajar", "Gita", "Joko", "Budi", "Maya"]
tangan_kanan = ["Doni", "Eka", "Hadi", "Rina", "Siti", "Budi", "Maya"]
print("Nama yang sama:", cari_nama_sama(tangan_kiri, tangan_kanan))
```

Sebagai perbandingan optimasi, pencarian bagian dalam (*inner loop*) yang sebelumnya berpola $O(n)$ dapat diganti dengan *binary search* berpola **$O(\log n)$** seperti pada bagian 5.2, dengan syarat daftar `nama_kanan` diurutkan terlebih dahulu. Dengan mengganti pencarian linear di dalam perulangan menjadi $O(\log n)$, kompleksitas keseluruhan turun drastis dari $O(n^2)$ menjadi **$O(n \log n)$**, sehingga pada skala data besar jumlah tahapannya jauh lebih efisien.

```python
def cari_nama_terurut(nama_terurut, target):
    kiri = 0
    kanan = len(nama_terurut) - 1

    while kiri <= kanan:
        tengah = (kiri + kanan) // 2
        if nama_terurut[tengah] == target:
            return tengah
        elif nama_terurut[tengah] < target:
            kiri = tengah + 1
        else:
            kanan = tengah - 1

    return -1

def cari_nama_sama(nama_kiri, nama_kanan):
    nama_kanan_urut = sorted(nama_kanan)  # Syarat binary search: data harus terurut
    nama_cocok = []
    for nama in nama_kiri:
        if cari_nama_terurut(nama_kanan_urut, nama) != -1:
            nama_cocok.append(nama)
    return nama_cocok

tangan_kiri = ["Andi", "Cici", "Fajar", "Gita", "Joko", "Budi", "Maya"]
tangan_kanan = ["Doni", "Eka", "Hadi", "Rina", "Siti", "Budi", "Maya"]
print("Nama yang sama:", cari_nama_sama(tangan_kiri, tangan_kanan))
```

Dengan mengenali pola implementasi masing-masing kompleksitas di atas, pengembang dapat menerapkan prinsip Big-O secara langsung saat merancang solusi kode maupun saat menghadapi evaluasi teknis.

---

## 6. Penerapan Praktis dalam Pengembangan Kode dan Wawancara Teknis

Pemahaman mengenai Notasi Big-O tidak hanya berhenti pada teori, melainkan menjadi kebiasaan berpikir yang krusial saat membangun perangkat lunak. Materi sumber menekankan dua poin praktis utama yang perlu diterapkan oleh setiap pemelajar algoritma:

* **Evaluasi Skalabilitas Sebelum Menulis Kode**: Biasakan untuk selalu bertanya kepada diri sendiri sebelum menulis kode, apakah logika yang dirancang akan tetap aman apabila suatu saat jumlah datanya sudah mencapai jutaan. Kebiasaan ini membantu mencegah munculnya kode berpola $O(n^2)$ yang tampak berjalan lancar saat datanya masih sedikit, tetapi melambat drastis ketika datanya membengkak.
* **Kesiapan Menghadapi Wawancara Kerja (*Interview*)**: Penguasaan konsep Big-O hampir pasti menjadi topik yang ditanyakan dalam proses wawancara kerja, terutama pada sesi *live coding* ketika kandidat diminta menganalisis efisiensi solusi yang mereka tulis.
