# 📊 Program Statistika Python — Nexora

Program sederhana berbasis Python untuk menghitung ukuran pemusatan data, yaitu **Mean, Median, dan Modus**. Program ini dibuat menggunakan Python dengan pendekatan pemrograman modular melalui pemisahan fungsi agar kode lebih mudah dipahami dan dikembangkan.

## ✨ Fitur

Program ini menyediakan tiga fitur utama:

| Fitur | Deskripsi |
|---|---|
| **Mean** | Menghitung nilai rata-rata dari seluruh data. |
| **Median** | Menentukan nilai tengah setelah data diurutkan. |
| **Modus** | Menentukan nilai yang paling sering muncul. |

### Fitur Tambahan
- Validasi input agar data yang dimasukkan harus berupa angka.
- Mendukung input menggunakan spasi maupun koma.
- Mengurutkan data secara otomatis.
- Mendukung perhitungan bilangan desimal.
- Menampilkan hasil dengan format angka yang lebih rapi.
- Menangani kondisi ketika tidak terdapat modus.

## 🛠️ Teknologi yang Digunakan

- **Python 3**
- Built-in Python Functions
- Dictionary
- List Comprehension
- Exception Handling

Tidak memerlukan library eksternal atau instalasi package tambahan.

## 📋 Persyaratan Sistem

Sebelum menjalankan program, pastikan perangkat sudah memiliki:

1. Python 3 terinstal.
2. Git (opsional, jika ingin melakukan clone repository).
3. Terminal, Command Prompt, atau PowerShell.

Periksa instalasi Python dengan perintah:

```bash
python --version
```

Jika menggunakan Linux atau macOS:

```bash
python3 --version
```

## 🚀 Cara Instalasi

### 1. Clone Repository

Buka terminal atau Command Prompt, kemudian jalankan:

```bash
git clone https://github.com/KipenDev/proyek-kolaborasi-python-nexora.git
```

### 2. Masuk ke Folder Project

```bash
cd proyek-kolaborasi-python-nexora
```

### 3. Jalankan Program

**Windows:**

```bash
python main.py
```

**Linux / macOS:**

```bash
python3 main.py
```

Program akan langsung berjalan melalui terminal.

## 💻 Cara Penggunaan

Setelah program dijalankan, akan muncul pilihan menu:

```text
FITUR
1. Hitung Mean
2. Hitung Median
3. Hitung Modus

Pilih:
```

Masukkan nomor sesuai perhitungan yang ingin dilakukan.

### Contoh 1 — Menghitung Mean

```text
FITUR
1. Hitung Mean
2. Hitung Median
3. Hitung Modus

Pilih: 1
Masukkan data (pisahkan dengan spasi atau koma): 10 20 30 40 50

Mean   : 30
```

### Contoh 2 — Menghitung Median

```text
Pilih: 2
Masukkan data (pisahkan dengan spasi atau koma): 10 20 30 40 50

Median : 30
```

### Contoh 3 — Menghitung Modus

```text
Pilih: 3
Masukkan data (pisahkan dengan spasi atau koma): 10 20 20 30 40

Modus  : 20
```

## 📁 Struktur Repository

```text
proyek-kolaborasi-python-nexora/
│
├── main.py       # Program utama perhitungan statistika
└── README.md     # Dokumentasi project
```

## 🧮 Penjelasan Fungsi

Program menggunakan beberapa fungsi yang memiliki tanggung jawab masing-masing:

| Fungsi | Kegunaan |
|---|---|
| `validasi_data()` | Memvalidasi dan mengurutkan data. |
| `format_angka()` | Merapikan format angka hasil perhitungan. |
| `hitung_mean()` | Menghitung nilai rata-rata. |
| `hitung_median()` | Menghitung nilai tengah. |
| `hitung_modus()` | Menghitung nilai yang paling sering muncul. |
| `baca_data()` | Membaca input dari pengguna. |
| `main()` | Menjalankan alur utama program. |

## ⚠️ Penanganan Error

Program memiliki validasi untuk beberapa kondisi:

- Data kosong: program menampilkan pesan `Data tidak boleh kosong.`
- Input bukan angka: program menampilkan pesan `Semua data harus berupa angka.`
- Pilihan menu tidak tersedia: program menampilkan pesan `Pilihan tidak valid.`

## 👥 Kontributor

Project ini merupakan bagian dari tugas kolaborasi mata kuliah **Pengenalan Pemrograman**.

**Universitas Sam Ratulangi Manado**

Repository: [proyek-kolaborasi-python-nexora](https://github.com/KipenDev/proyek-kolaborasi-python-nexora)

---

<p align="center">
  Dibuat menggunakan ❤️ dan Python.
</p>
