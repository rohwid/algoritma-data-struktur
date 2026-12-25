# 7. Efficient Sorting

Algoritma pengurutan dasar seperti Bubble Sort, Selection Sort, dan Insertion Sort relatif mudah dipahami dan bekerja dengan baik ketika jumlah data masih kecil, misalnya hanya lima angka. Namun, ketika volume data membengkak hingga mencapai satu juta angka, pendekatan sederhana tersebut menjadi sangat lambat. Dokumen ini membahas konsep pengurutan yang lebih efisien berdasarkan materi pembelajaran *07_efficient_sorting.mp4*, mencakup strategi pemecahan data pada **Merge Sort** dan **Quick Sort**, alasan munculnya kompleksitas $O(n \log n)$, perbandingan performa serta *trade-off* antar algoritma, hingga ilustrasi implementasi programnya secara terpisah dalam bahasa Python.

---

## 1. Mengapa Sorting Efisien Dibutuhkan Saat Data Membesar

Pada materi pengurutan dasar sebelumnya, Bubble Sort, Selection Sort, dan Insertion Sort memiliki kompleksitas $O(n^2)$. Kompleksitas ini memadai untuk skala kecil, tetapi ketika jumlah data yang harus diurutkan mencapai satu juta angka, jumlah tahapan pemrosesannya melonjak drastis sehingga waktu eksekusinya menjadi sangat lama.

Untuk mengatasi hambatan tersebut, diperlukan pendekatan pengurutan yang lebih efisien dengan ide dasar yang sederhana: **membagi data menjadi bagian-bagian kecil**, lalu memproses bagian-bagian tersebut hingga seluruh data berada dalam kondisi terurut. Materi sumber memfokuskan pembahasan pada dua algoritma utama yang menerapkan pendekatan pembagian data ini, yaitu **Merge Sort** dan **Quick Sort**.

> **Inti Pendekatan Efisien:** Daripada memproses seluruh data besar sekaligus dalam pola kuadratik, data dipecah menjadi bagian-bagian lebih kecil agar proses pengurutannya jauh lebih cepat.

Dari gagasan pemecahan data inilah muncul dua mekanisme berbeda dalam menyusun kembali angka-angka yang telah dibagi, dimulai dari Merge Sort.

---

## 2. Merge Sort: Membagi Hingga Satu Elemen dan Menggabungkan Secara Terurut

**Merge Sort** bekerja dalam dua fase utama: memecah data hingga ke ukuran terkecil, lalu menggabungkannya kembali dalam keadaan terurut. Materi sumber mencontohkan cara kerja algoritma ini menggunakan deretan lima angka acak: `5, 2, 4, 1, 3`.

### 2.1. Fase Pemecahan (*Divide*)

Pada tahap awal, kumpulan data dibagi menjadi dua bagian secara berulang hingga setiap bagian hanya menyisakan **satu angka**. Pada contoh `5, 2, 4, 1, 3`, pembagian pertama memisahkan data menjadi kelompok `[5, 2]` dan kelompok `[4, 1, 3]`, lalu setiap kelompok terus dibagi lagi sampai seluruh angka berdiri sendiri-sendiri.

Alasan pemecahan harus berhenti tepat pada satu angka sangat mendasar: **satu angka sudah pasti berada dalam keadaan terurut**. Setelah seluruh elemen terpisah menjadi bagian tunggal yang masing-masing sudah terurut, algoritma siap masuk ke fase penyusunan kembali.

### 2.2. Fase Penggabungan (*Merge*) dan Cara Pemindahan Data

Setelah seluruh angka terpisah, bagian-bagian tersebut digabungkan kembali secara berurutan dengan membandingkan nilainya. Mengikuti contoh pada materi sumber, alur penggabungannya berjalan sebagai berikut:

1. Angka `5` dan `2` dibandingkan lalu digabungkan secara berurutan menjadi `[2, 5]`.
2. Angka `1` dan `3` dibandingkan lalu digabungkan menjadi `[1, 3]`.
3. Angka `4` kemudian digabungkan ke dalam kelompok `[1, 3]` sehingga tersusun menjadi `[1, 3, 4]`.
4. Kelompok `[2, 5]` dan `[1, 3, 4]` digabungkan hingga menghasilkan urutan akhir yang benar, yaitu `[1, 2, 3, 4, 5]`.

Satu karakteristik mekanis yang perlu diperhatikan pada Merge Sort adalah algoritma ini **tidak menukar posisi angka secara langsung** di tempat asalnya. Sebaliknya, Merge Sort membandingkan nilai lalu **memindahkan angka ke tempat baru** sesuai urutannya. Karena membutuhkan ruang penampungan baru saat menggabungkan bagian-bagian data, algoritma ini memerlukan memori tambahan, tetapi menawarkan performa yang lebih konsisten.

Berbeda dengan Merge Sort yang membagi data berdasarkan posisi tengah lalu menggabungkannya di ruang baru, Quick Sort menempuh jalur partisi menggunakan nilai patokan.

---

## 3. Quick Sort: Mempartisi Data Berdasarkan Pivot

**Quick Sort** mengurutkan data dengan cara menentukan satu angka sebagai **pivot** atau patokan, lalu memisahkan elemen lainnya ke sisi kiri dan kanan berdasarkan perbandingannya terhadap pivot tersebut.

Menggunakan contoh data yang sama (`5, 2, 4, 1, 3`), materi sumber mendemonstrasikan langkah kerja Quick Sort sebagai berikut:

1. **Menentukan Pivot**: Angka `3` dipilih sebagai pivot (patokan).
2. **Mempartisi ke Kiri dan Kanan**: Angka yang lebih kecil dari pivot ditempatkan di sebelah kiri, sedangkan angka yang lebih besar ditempatkan di sebelah kanan. Dengan patokan `3`, angka `2` dan `1` berada di sebelah kiri, sementara angka `5` dan `4` berada di sebelah kanan.
3. **Mengulang Proses**: Langkah pemilihan pivot dan pemisahan kiri-kanan ini diulang kembali pada masing-masing bagian hingga seluruh angka tersusun menjadi `1, 2, 3, 4, 5`.

Dari sisi penggunaan sumber daya, Quick Sort cenderung **lebih hemat memori** dan **biasanya lebih cepat** dibandingkan Merge Sort. Namun, kecepatannya sangat bergantung pada pemilihan pivot. Apabila pemilihan pivot kurang beruntung, proses pembagiannya menjadi tidak seimbang sehingga algoritma melambat; dalam kondisi terburuk, kompleksitas Quick Sort bahkan dapat turun menjadi $O(n^2)$.

Karakteristik pembagian data pada kedua algoritma ini membawa kita pada pemahaman mengenai kelas kompleksitas baru yang lebih cepat dari kuadratik, tetapi berbeda dari logaritmik murni.

---

## 4. Memahami Kompleksitas $O(n \log n)$ dan Dampaknya pada Satu Juta Data

Pertanyaan yang sering muncul adalah mengapa Merge Sort dan Quick Sort tidak memiliki kompleksitas $O(\log n)$ seperti Binary Search, padahal keduanya sama-sama menggunakan pendekatan pembagian data. Jawabannya terletak pada cakupan data yang disentuh: **Merge Sort dan Quick Sort tetap harus memproses setiap elemen data**.

Oleh karena itu, perhitungan kompleksitasnya tidak hanya menghitung jumlah level pembagian ($\log n$), tetapi juga memperhitungkan **berapa banyak data yang diproses di setiap levelnya** ($n$). Kombinasi kedua faktor inilah yang menghasilkan kompleksitas baru bernama **$O(n \log n)$**.

Perbedaan antara $O(n^2)$ dan $O(n \log n)$ menjadi sangat mencolok ketika diuji pada skenario **1 juta data ($N = 1.000.000$)**:

| Kelas Kompleksitas | Algoritma Terkait | Estimasi Tahapan ($N = 1.000.000$) |
| :--- | :--- | :--- |
| **$O(n^2)$** | Bubble Sort, Selection Sort, Insertion Sort | Sekitar **1 triliun** tahapan |
| **$O(n \log n)$** | Merge Sort dan Quick Sort (rata-rata) | Sekitar **20 juta** tahapan |

Selisih antara sekitar 1 triliun tahapan dan sekitar 20 juta tahapan menunjukkan betapa besar pengaruh pemilihan algoritma terhadap kinerja sistem saat volume data meningkat.

---

## 5. Perbandingan Trade-Off: Sorting Sederhana, Merge Sort, dan Quick Sort

Tidak ada satu algoritma yang sempurna untuk segala situasi. Materi sumber merangkum kelebihan dan keterbatasan masing-masing kelompok algoritma agar pengembang dapat memilih pendekatan yang paling sesuai dengan kebutuhan data dan memori.

| Algoritma | Kompleksitas Rata-Rata | Kelebihan Utama | Keterbatasan / Risiko |
| :--- | :--- | :--- | :--- |
| **Bubble Sort, Selection Sort, Insertion Sort** | $O(n^2)$ | Lebih mudah dipahami dan cocok untuk data berukuran kecil. | Proses sangat lambat dan tidak cocok untuk mengolah data dalam jumlah besar. |
| **Merge Sort** | $O(n \log n)$ | Performa lebih konsisten di berbagai kondisi data. | Membutuhkan memori tambahan untuk proses penggabungan (*merging*). |
| **Quick Sort** | $O(n \log n)$ | Lebih hemat memori dan biasanya lebih cepat dalam praktik. | Performa bergantung pada pemilihan pivot; dalam kondisi terburuk bisa mencapai $O(n^2)$. |

Semakin besar jumlah data yang harus diurutkan, semakin krusial pula keputusan dalam memilih algoritma yang tepat. Pemahaman atas cara kerja masing-masing algoritma tersebut dapat dilihat lebih jelas melalui ilustrasi implementasinya dalam kode Python.

---

## 6. Simulasi Visual Merge Sort dan Quick Sort (Mermaid Graph)

Diagram berikut memvisualisasikan cara kerja pemecahan dan penggabungan pada **Merge Sort** serta partisi berbasis **pivot** pada **Quick Sort** menggunakan contoh data `5, 2, 4, 1, 3`.

### 7.1. Simulasi Merge Sort (Fase Divide dan Merge)

Data dipecah berulang kali hingga setiap bagian menyisakan satu angka, lalu digabungkan kembali secara berurutan menjadi `[1, 2, 3, 4, 5]`.

<div align="center">

```mermaid
graph TD
    A["5, 2, 4, 1, 3"] -->|Divide| B["5, 2"]
    A -->|Divide| C["4, 1, 3"]
    B -->|Divide| D["5"]
    B -->|Divide| E["2"]
    C -->|Divide| F["4"]
    C -->|Divide| G["1, 3"]
    G -->|Divide| H["1"]
    G -->|Divide| I["3"]

    D -->|Merge| J["2, 5"]
    E -->|Merge| J
    H -->|Merge| K["1, 3"]
    I -->|Merge| K
    F -->|Merge| L["1, 3, 4"]
    K -->|Merge| L
    J -->|Merge Akhir| M["1, 2, 3, 4, 5"]
    L -->|Merge Akhir| M

    style M fill:#d4edda,stroke:#28a745,stroke-width:2px
```

</div>

### 7.2. Simulasi Quick Sort (Partisi dengan Pivot `3`)

Angka `3` dipilih sebagai patokan (*pivot*). Nilai yang lebih kecil ditempatkan di sebelah kiri (`2, 1`), sedangkan nilai yang lebih besar ditempatkan di sebelah kanan (`5, 4`), lalu proses partisi diulang pada tiap bagian.

<div align="center">

```mermaid
graph TD
    A["5, 2, 4, 1, 3 (Pivot: 3)"] -->|"Lebih kecil dari 3"| B["2, 1"]
    A -->|"Pivot tetap"| P3(("3"))
    A -->|"Lebih besar dari 3"| C["5, 4"]

    B -->|"Pivot: 1"| B1(("1"))
    B -->|"Lebih besar dari 1"| B2["2"]

    C -->|"Pivot: 4"| C1(("4"))
    C -->|"Lebih besar dari 4"| C2["5"]

    style P3 fill:#fff3cd,stroke:#ffc107,stroke-width:2px
    style B1 fill:#fff3cd,stroke:#ffc107,stroke-width:2px
    style C1 fill:#fff3cd,stroke:#ffc107,stroke-width:2px
```

</div>

---

## 7. Ilustrasi Implementasi Program dalam Bahasa Python

Bagian ini menyajikan contoh program ilustratif dalam bahasa pemrograman Python untuk mempraktikkan cara kerja **Merge Sort** dan **Quick Sort** menggunakan contoh data `5, 2, 4, 1, 3` dari materi sumber. Masing-masing algoritma dipisahkan ke dalam subbagian tersendiri agar mekanisme pemecahan-penggabungan dan partisi pivot dapat diamati secara jelas.

### 7.1. Contoh Merge Sort

Implementasi berikut membagi daftar menjadi dua bagian hingga tersisa satu elemen, lalu membandingkan dan memindahkan angka ke dalam daftar baru secara berurutan.

```python
def merge_sort(data):
    if len(data) <= 1:
        return data  # Satu angka sudah pasti terurut

    tengah = len(data) // 2
    kiri = merge_sort(data[:tengah])
    kanan = merge_sort(data[tengah:])

    return gabung(kiri, kanan)


def gabung(kiri, kanan):
    hasil = []
    i = 0
    j = 0

    while i < len(kiri) and j < len(kanan):
        if kiri[i] <= kanan[j]:
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1

    hasil.extend(kiri[i:])
    hasil.extend(kanan[j:])
    return hasil


angka = [5, 2, 4, 1, 3]
print("Hasil Merge Sort:", merge_sort(angka))
```

### 7.2. Contoh Quick Sort

Implementasi berikut memilih elemen pivot (sebagai patokan), menempatkan angka yang lebih kecil di sebelah kiri dan angka yang lebih besar di sebelah kanan, lalu mengulanginya hingga seluruh data terurut.

```python
def quick_sort(data):
    if len(data) <= 1:
        return data

    pivot = data[-1]  # Memilih angka terakhir (3 pada pemanggilan awal) sebagai pivot
    kiri = [x for x in data[:-1] if x <= pivot]
    kanan = [x for x in data[:-1] if x > pivot]

    return quick_sort(kiri) + [pivot] + quick_sort(kanan)


angka = [5, 2, 4, 1, 3]
print("Hasil Quick Sort:", quick_sort(angka))
```
