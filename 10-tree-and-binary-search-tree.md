# 10. Tree dan Binary Search Tree

Pada pembahasan sebelumnya, Hash Table terbukti sangat cepat untuk mencari data, namun tidak mampu menjaga data dalam keadaan berurutan. Di sisi lain, Binary Search dapat mencari data dengan sangat cepat pada *array* yang terurut, tetapi penambahan data baru ke dalam *array* tersebut memaksa terjadinya proses pergeseran elemen yang lambat. Untuk menjawab kebutuhan akan struktur data yang mampu menjaga data tetap terurut, mudah dicari, sekaligus mudah ditambah tanpa harus menggeser elemen, digunakanlah struktur data bercabang bernama **Binary Search Tree (BST)**. Dokumen ini menguraikan konsep dasar **Tree** dan **Binary Search Tree** berdasarkan materi pembelajaran *10_tree_and_binary_search_tree.mp4*, mencakup istilah fundamental, mekanisme penyusunan serta pencarian data, analisis kompleksitas Big-O beserta pengaruh keseimbangan pohon, perbandingan dengan struktur data lain, simulasi visual menggunakan diagram Mermaid, hingga ilustrasi implementasi program secara terpisah dalam bahasa Python.

---

## 1. Mengenal Struktur Data Tree dan Binary Tree

Berbeda dengan *array* yang menyimpan data secara berjajar lurus, struktur data **Tree** menyusun data dalam bentuk bercabang. Cara paling mudah untuk membayangkan konsep ini adalah dengan melihat struktur folder di dalam komputer: terdapat satu folder utama di bagian paling atas, yang di dalamnya berisi folder-folder serta berkas (*file*) lainnya.

Di dalam struktur Tree, terdapat beberapa istilah dasar yang merepresentasikan hubungan antarelemennya:

* **Root**: Titik yang berada di posisi paling atas sebagai pangkal dari keseluruhan pohon.
* **Node**: Sebutan untuk setiap titik atau elemen data yang berada di dalam pohon.
* **Parent**: *Node* yang memiliki cabang atau anak di bawahnya.
* **Child**: Cabang-cabang yang berada di bawah suatu *parent*.
* **Node Tanpa Anak**: *Node* yang berada di ujung paling bawah karena tidak memiliki cabang anak lagi.

Dari konsep Tree umum tersebut, terdapat bentuk khusus yang disebut **Binary Tree**. Pada Binary Tree, setiap *node* dibatasi hanya boleh memiliki **maksimal dua anak**, yaitu cabang sebelah **kiri** dan cabang sebelah **kanan**. Pembatasan dua cabang inilah yang menjadi fondasi bagi terciptanya Binary Search Tree ketika aturan perbandingan nilai diterapkan.

---

## 2. Aturan Binary Search Tree (BST) dan Cara Kerjanya

Ketika sebuah Binary Tree diberikan aturan penempatan nilai yang ketat, struktur tersebut berubah menjadi **Binary Search Tree (BST)**. Aturan utama pada BST adalah bahwa **angka di sebelah kiri harus lebih kecil daripada nilai *node*-nya**, sedangkan **angka di sebelah kanan harus lebih besar daripada nilai *node*-nya**. Aturan ini wajib berlaku di **setiap *node*** di dalam pohon, bukan hanya pada bagian *root* saja.

> **Inti Konsep:** Pada setiap *node* di dalam Binary Search Tree, seluruh nilai di cabang kiri selalu lebih kecil daripada *node* tersebut, sedangkan seluruh nilai di cabang kanan selalu lebih besar.

### 2.1. Menyusun Pohon tanpa Menggeser Data

Untuk melihat bagaimana BST menjaga keterurutan tanpa perlu menggeser elemen seperti pada *array*, materi sumber mencontohkan penyusunan pohon menggunakan deretan angka `5, 2, 4, 1, 3` secara bertahap:

1. **Angka `5`**: Menjadi *root* (titik paling atas) karena merupakan data pertama yang masuk.
2. **Angka `2`**: Dibandingkan dengan `5`. Karena `2` lebih kecil dari `5`, angka ini ditempatkan di sisi **kiri** `5`.
3. **Angka `4`**: Dimulai dari `5`, `4` lebih kecil dari `5` sehingga bergerak ke kiri dan bertemu `2`. Karena `4` lebih besar dari `2`, angka ini ditempatkan di sebelah **kanan** `2`.
4. **Angka `1`**: Dimulai dari `5` (`1 < 5`, ke kiri), lalu bertemu `2` (`1 < 2`, ke kiri). Angka `1` ditempatkan di sisi **kiri** `2`.
5. **Angka `3`**: Dimulai dari `5` (`3 < 5`, ke kiri), bertemu `2` (`3 > 2`, ke kanan), lalu bertemu `4` (`3 < 4`, ke kiri). Angka `3` disimpan di sisi **kiri** `4`.

Melalui lima langkah perbandingan tersebut, seluruh data langsung tersusun ke dalam struktur pohon yang terorganisasi tanpa satu kali pun melakukan pergeseran data.

### 2.2. Mencari Data dan Pembacaan In-Order

Mekanisme pencarian pada BST bekerja dengan menelusuri cabang sesuai aturan perbandingan nilai. Sebagai contoh, apabila kita ingin mencari angka **`3`** pada pohon yang baru saja dibentuk, prosesnya berjalan dari *root*:

1. Mulai dari *root* yaitu `5`: karena `3` lebih kecil dari `5`, pencarian langsung diarahkan ke sebelah **kiri** menuju `2`.
2. Pada *node* `2`: karena `3` lebih besar dari `2`, pencarian berlanjut ke sebelah **kanan** menuju `4` (cabang kiri berisi angka `1` tidak perlu diperiksa sama sekali).
3. Pada *node* `4`: karena `3` lebih kecil dari `4`, pencarian bergeser ke sebelah **kiri**.
4. Angka `3` ditemukan pada langkah keempat.

Pencarian ini hanya membutuhkan **4 kali pengecekan**, lebih sedikit dibandingkan Linear Search yang membutuhkan 5 kali pengecekan pada contoh data yang sama. Apabila penelusuran cabang berakhir pada posisi yang kosong, hal tersebut menandakan bahwa data yang dicari memang tidak ditemukan di dalam pohon.

Selain kemudahan pencarian, BST memiliki satu keunggulan tambahan: apabila isi pohon dibaca dengan urutan **kiri, lalu *node*-nya, kemudian kanan** (metode yang disebut ***in-order***), hasilnya akan otomatis keluar dalam keadaan terurut, yaitu `1, 2, 3, 4, 5`. Dengan demikian, kita bisa memperoleh data yang sudah berurutan tanpa harus melakukan proses pengurutan (*sorting*) ulang, berbeda dengan Hash Table yang datanya tidak terurut. Efisiensi seluruh operasi pencarian tersebut sangat ditentukan oleh seberapa dalam atau tinggi pohon yang terbentuk.

---

## 3. Kompleksitas Big-O dan Pengaruh Keseimbangan Pohon

Setiap kali melakukan satu kali pengecekan di dalam BST, posisi pencarian selalu turun satu level ke bawah. Oleh karena itu, cepat atau lambatnya operasi menambah maupun mencari data bergantung langsung pada **tinggi (jumlah level) pohonnya**.

Pada kondisi pohon yang **seimbang**, tinggi pohon berada di kisaran $\log n$. Hal ini membuat operasi menambah maupun mencari data memiliki kompleksitas waktu **$O(\log n)$**. Sebagai gambaran efisiensi pada skala besar, untuk menampung **1 juta data** ($N = 1.000.000$), sebuah pohon yang seimbang hanya memerlukan sekitar **20 level** saja.

Namun, bentuk dan tinggi sebuah BST sangat bergantung pada **urutan data saat dimasukkan**. Perbandingan tiga urutan masukan untuk lima angka yang sama berikut ini memperlihatkan perbedaan tinggi pohon yang dihasilkan:

| Urutan Data Masuk | Jumlah Level Pohon | Kondisi Bentuk Pohon | Dampak Kompleksitas |
| :--- | :--- | :--- | :--- |
| **`3, 2, 4, 1, 5`** | **3 level** (ideal) | Pohon seimbang | $O(\log n)$ |
| **`5, 2, 4, 1, 3`** | **4 level** | Sedikit lebih tinggi dari kondisi ideal | Mendekati $O(\log n)$ |
| **`1, 2, 3, 4, 5`** | **5 level** | Miring ke kanan menyerupai *Linked List* | Menurun menjadi **$O(n)$** |

Ketika data yang masuk sudah dalam keadaan terurut seperti `1, 2, 3, 4, 5`, setiap angka baru selalu lebih besar daripada angka sebelumnya sehingga semuanya masuk ke cabang sebelah kanan. Akibatnya, pohon menjadi miring seperti *Linked List* dengan 5 level. Untuk mencari angka `5` pada kondisi tersebut, program terpaksa melakukan 5 kali pengecekan secara berurutan sehingga efisiensinya jatuh menjadi **$O(n)$**. Untuk mengatasi masalah pohon miring ini, terdapat jenis pohon khusus yang mampu menyeimbangkan dirinya sendiri secara otomatis. Karakteristik inilah yang menjadi pertimbangan utama saat membandingkan BST dengan struktur data lain yang telah dipelajari sebelumnya.

---

## 4. Perbandingan Array Terurut, Hash Table, dan Binary Search Tree

Pemilihan struktur data antara *Array* yang terurut, Hash Table, dan Binary Search Tree bergantung pada prioritas operasi yang paling sering dilakukan oleh aplikasi. Tabel berikut merangkum perbedaan karakter ketiganya berdasarkan materi sumber:

| Struktur Data | Keterurutan Data | Kemudahan Pencarian | Kemudahan Menambah Data | Catatan Penting |
| :--- | :--- | :--- | :--- | :--- |
| **Array Terurut** | Terurut | Cepat dengan Binary Search | Lambat karena harus menggeser data | Cocok jika data jarang berubah |
| **Hash Table** | Tidak terurut | Sangat cepat berdasarkan kunci | Cepat | Tidak mendukung pembacaan data secara terurut |
| **Binary Search Tree** | Terurut (via *in-order*) | Cepat ($O(\log n)$ jika seimbang) | Mudah tanpa menggeser data | Kompleksitas $O(\log n)$ hanya berlaku apabila pohon seimbang |

Berdasarkan perbandingan tersebut, **Binary Search Tree** merupakan pilihan yang tepat apabila sebuah sistem membutuhkan data yang **tetap terurut, mudah dicari, dan mudah ditambahkan** secara dinamis.

---

## 5. Simulasi Visual Binary Search Tree

Bagian ini menampilkan simulasi visual struktur Binary Search Tree menggunakan diagram **Mermaid** agar bentuk percabangan, jalur pencarian, serta perbedaan pohon seimbang dan pohon miring dapat diamati secara langsung.

### 5.1. Simulasi Penyusunan BST (`5, 2, 4, 1, 3`)

Pada urutan masuk `5, 2, 4, 1, 3`, angka `5` menjadi *root*, lalu setiap angka berikutnya diarahkan ke kiri jika lebih kecil atau ke kanan jika lebih besar, sehingga membentuk pohon dengan **4 level**:

<div align="center">

```mermaid
graph TD
    N5((5 - Root)) -->|Kiri < 5| N2((2))
    N5 -->|Kanan > 5| K5[Kosong]
    N2 -->|Kiri < 2| N1((1))
    N2 -->|Kanan > 2| N4((4))
    N4 -->|Kiri < 4| N3((3))
    N4 -->|Kanan > 4| K4[Kosong]

    style K5 fill:none,stroke:#ccc,stroke-dasharray: 5 5,color:#888
    style K4 fill:none,stroke:#ccc,stroke-dasharray: 5 5,color:#888
```

</div>

### 5.2. Simulasi Pencarian Angka `3`

Saat mencari angka `3`, penelusuran dimulai dari *root* `5` dan hanya mengikuti cabang yang sesuai sehingga angka `1` tidak perlu diperiksa. Total pengecekan yang dibutuhkan adalah **4 kali** (ditandai warna hijau):

<div align="center">

```mermaid
graph TD
    N5((1. Cek 5)) -->|3 < 5, ke kiri| N2((2. Cek 2))
    N2 -->|diabaikan| N1((1))
    N2 -->|3 > 2, ke kanan| N4((3. Cek 4))
    N4 -->|3 < 4, ke kiri| N3((4. Ketemu: 3))

    style N5 fill:#d4edda,stroke:#28a745,stroke-width:2px
    style N2 fill:#d4edda,stroke:#28a745,stroke-width:2px
    style N4 fill:#d4edda,stroke:#28a745,stroke-width:2px
    style N3 fill:#28a745,stroke:#1e7e34,color:#fff,stroke-width:2px
    style N1 fill:#f8f9fa,stroke:#ccc,color:#999
```

</div>

### 5.3. Simulasi Perbandingan Pohon Seimbang vs. Pohon Miring

Urutan data masuk sangat memengaruhi tinggi level pohon yang terbentuk:

**A. Urutan `3, 2, 4, 1, 5` (Seimbang, 3 level)**

<div align="center">

```mermaid
graph TD
    N3((3 - Root)) -->|Kiri| N2((2))
    N3 -->|Kanan| N4((4))
    N2 -->|Kiri| N1((1))
    N4 -->|Kanan| N5((5))
```

</div>

**B. Urutan `1, 2, 3, 4, 5` (Miring seperti *Linked List*, 5 level, kompleksitas $O(n)$)**

<div align="center">

```mermaid
graph TD
    N1((1 - Root)) -->|Kanan| N2((2))
    N2 -->|Kanan| N3((3))
    N3 -->|Kanan| N4((4))
    N4 -->|Kanan| N5((5))
```

</div>

---

## 6. Ilustrasi Implementasi Program dalam Bahasa Python

*(Catatan: Kode program Python di bawah ini merupakan ilustrasi implementasi untuk mempraktikkan konsep Tree dan Binary Search Tree dari materi sumber, yang dipisahkan berdasarkan jenis operasi dan skenario.)*

### 6.1. Struktur Node, Penyusunan BST, dan Pencarian Data

Ilustrasi berikut mendefinisikan struktur dasar `Node` yang memiliki cabang `kiri` dan `kanan`, lalu membangun BST dari urutan data `5, 2, 4, 1, 3` dan mencari angka `3` sambil menghitung jumlah pengecekan yang terjadi.

```python
class Node:
    def __init__(self, nilai):
        self.nilai = nilai
        self.kiri = None
        self.kanan = None


def tambah_node(akar, nilai):
    if akar is None:
        return Node(nilai)
    if nilai < akar.nilai:
        akar.kiri = tambah_node(akar.kiri, nilai)
    elif nilai > akar.nilai:
        akar.kanan = tambah_node(akar.kanan, nilai)
    return akar


def cari_bst(akar, target):
    sekarang = akar
    jumlah_cek = 0
    while sekarang is not None:
        jumlah_cek += 1
        if target == sekarang.nilai:
            return True, jumlah_cek
        elif target < sekarang.nilai:
            sekarang = sekarang.kiri
        else:
            sekarang = sekarang.kanan
    return False, jumlah_cek


# Membangun BST dengan urutan 5, 2, 4, 1, 3
root = None
for angka in [5, 2, 4, 1, 3]:
    root = tambah_node(root, angka)

ditemukan, cek = cari_bst(root, 3)
print(f"Angka 3 ditemukan? {ditemukan} (dalam {cek} kali pengecekan)")
```

### 6.2. Pembacaan In-Order untuk Menghasilkan Data Terurut

Ilustrasi berikut mempraktikkan penelusuran *in-order* (kiri, *node*, lalu kanan) pada pohon yang telah dibuat pada bagian 6.1 untuk membuktikan bahwa hasilnya otomatis terurut menjadi `[1, 2, 3, 4, 5]`.

```python
def baca_in_order(akar, hasil=None):
    if hasil is None:
        hasil = []
    if akar is not None:
        baca_in_order(akar.kiri, hasil)    # 1. Baca cabang kiri
        hasil.append(akar.nilai)           # 2. Baca node saat ini
        baca_in_order(akar.kanan, hasil)   # 3. Baca cabang kanan
    return hasil


print("Hasil pembacaan in-order:", baca_in_order(root))
```

### 6.3. Perbandingan Tinggi Pohon Seimbang vs. Pohon Miring

Ilustrasi berikut membandingkan jumlah level (tinggi pohon) dari tiga urutan masukan pada materi sumber: `[3, 2, 4, 1, 5]` (seimbang), `[5, 2, 4, 1, 3]`, dan `[1, 2, 3, 4, 5]` (miring seperti *Linked List*).

```python
def hitung_level(akar):
    if akar is None:
        return 0
    return 1 + max(hitung_level(akar.kiri), hitung_level(akar.kanan))


def bangun_bst(daftar_angka):
    akar = None
    for angka in daftar_angka:
        akar = tambah_node(akar, angka)
    return akar


pohon_seimbang = bangun_bst([3, 2, 4, 1, 5])
pohon_contoh = bangun_bst([5, 2, 4, 1, 3])
pohon_miring = bangun_bst([1, 2, 3, 4, 5])

print("Tinggi pohon [3, 2, 4, 1, 5] (seimbang):", hitung_level(pohon_seimbang), "level")
print("Tinggi pohon [5, 2, 4, 1, 3] (contoh):  ", hitung_level(pohon_contoh), "level")
print("Tinggi pohon [1, 2, 3, 4, 5] (miring):  ", hitung_level(pohon_miring), "level")
```

---

## 7. Kesimpulan Praktis

Pemahaman terhadap **Tree** dan **Binary Search Tree** melengkapi pilihan struktur data yang dapat digunakan sesuai kebutuhan aplikasi:

* **Tree** adalah struktur data bercabang yang terdiri atas *root*, *node*, *parent*, *child*, dan *node* tanpa anak, dengan **Binary Tree** membatasi setiap *node* maksimal memiliki dua anak (kiri dan kanan).
* **Binary Search Tree (BST)** menambahkan aturan nilai kiri lebih kecil dan kanan lebih besar pada setiap *node*, sehingga data dapat ditambah tanpa menggeser elemen dan dibaca secara terurut melalui metode *in-order*.
* Kecepatan pencarian dan penambahan data sebesar **$O(\log n)$** pada BST hanya terjamin apabila kondisi pohon tetap **seimbang**, karena urutan data yang sudah terurut dapat membuat pohon miring seperti *Linked List* dan menurunkan performanya menjadi **$O(n)$**.
