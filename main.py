def validasi_data(data):
    """Memastikan data tersedia dan mengembalikan salinan yang terurut."""
    if not data:
        raise ValueError("Data tidak boleh kosong.")

    try:
        angka = [float(nilai) for nilai in data]
    except (TypeError, ValueError):
        raise ValueError("Semua data harus berupa angka.")

    return sorted(angka)


def format_angka(nilai):
    """Menghilangkan .0 pada bilangan bulat agar hasil lebih rapi."""
    if nilai == int(nilai):
        return str(int(nilai))
    return f"{nilai:.2f}".rstrip("0").rstrip(".")


def hitung_mean(data):
    """Menghitung rata-rata seluruh data."""
    angka = validasi_data(data)
    return sum(angka) / len(angka)


def hitung_median(data):
    """Menghitung nilai tengah dari data yang sudah divalidasi dan diurutkan."""
    angka = validasi_data(data)
    n = len(angka)
    tengah = n // 2

    if n % 2 == 1:
        return angka[tengah]

    return (angka[tengah - 1] + angka[tengah]) / 2


def hitung_modus(data):
    """Mengembalikan semua nilai yang paling sering muncul tanpa pustaka tambahan."""
    angka = validasi_data(data)

    # Menghitung frekuensi kemunculan setiap angka menggunakan dictionary biasa
    frekuensi = {}
    for nilai in angka:
        if nilai in frekuensi:
            frekuensi[nilai] += 1
        else:
            frekuensi[nilai] = 1

    # Mencari jumlah kemunculan tertinggi
    maks_kemunculan = max(frekuensi.values())

    # Jika semua angka memiliki frekuensi kemunculan yang sama, maka tidak ada modus
    if len(set(frekuensi.values())) == 1:
        return []

    # Mengembalikan daftar angka dengan frekuensi tertinggi (sudah terurut dari validasi_data)
    return [nilai for nilai, jumlah in frekuensi.items() if jumlah == maks_kemunculan]

def baca_data():
    """Membaca input pengguna dan mengubahnya menjadi list angka."""
    teks = input("Masukkan data (pisahkan dengan spasi atau koma): ")
    return teks.replace(",", " ").split()


def main():
    print("""FITUR
1. Hitung Mean
2. Hitung Median
3. Hitung Modus""")

    pilihan = input("Pilih: ").strip()

    if pilihan not in {"1", "2", "3"}:
        print("Pilihan tidak valid.")
        return

    data = baca_data()

    try:
        if pilihan == "1":
            hasil = hitung_mean(data)
            print(f"Mean   : {format_angka(hasil)}")
        elif pilihan == "2":
            hasil = hitung_median(data)
            print(f"Median : {format_angka(hasil)}")
        else:
            hasil = hitung_modus(data)
            if not hasil:
                print("Modus  : tidak ada (semua nilai muncul sama banyak).")
            else:
                teks = ", ".join(format_angka(n) for n in hasil)
                print(f"Modus  : {teks}")
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == '__main__':
    main()
