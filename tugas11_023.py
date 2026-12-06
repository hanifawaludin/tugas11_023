# ---------- Variabel Global ----------
kata_positif = {"keren", "bagus", "suka", "cepat", "membantu"}
kata_negatif = {"lambat", "jelek", "error", "rusak", "membosankan"}

# "Database" ulasan (list berisi kalimat yang sudah bersih)
daftar_ulasan = []


# ---------- Fungsi Pendukung ----------
def bersihkan_teks(teks):
    """Membersihkan teks: strip, lowercase, dan hapus tanda baca ! ? . ,"""
    teks = teks.strip().lower()
    for tanda in ["!", "?", ".", ","]:
        teks = teks.replace(tanda, "")
    # Rapikan spasi ganda yang mungkin muncul setelah tanda baca dihapus
    return " ".join(teks.split())


def ambil_semua_kata():
    """Menggabungkan semua ulasan menjadi satu string, lalu memecahnya jadi list kata."""
    teks_gabungan = " ".join(daftar_ulasan)
    return teks_gabungan.split()


def cek_ada_ulasan():
    """Mengembalikan True jika sudah ada ulasan tersimpan, jika belum tampilkan pesan."""
    if len(daftar_ulasan) == 0:
        print("[!] Belum ada ulasan tersimpan. Gunakan Fitur 1 terlebih dahulu.")
        return False
    return True


# ---------- Fitur 1: Input & Validasi Ulasan ----------
def input_ulasan():
    print("\n=== FITUR 1: INPUT & VALIDASI ULASAN ===")
    ulasan_mentah = input("Masukkan kalimat ulasan: ")
    ulasan_bersih = bersihkan_teks(ulasan_mentah)

    if ulasan_bersih == "":
        print("[ERROR] Ulasan kosong setelah dibersihkan. Data tidak disimpan.")
        return

    daftar_ulasan.append(ulasan_bersih)
    print(f"[OK] Ulasan berhasil disimpan: \"{ulasan_bersih}\"")
    print(f"Total ulasan tersimpan: {len(daftar_ulasan)}")


# ---------- Fitur 2: Analisis Sentimen Sederhana ----------
def analisis_sentimen():
    print("\n=== FITUR 2: ANALISIS SENTIMEN ===")
    if not cek_ada_ulasan():
        return

    skor_positif = 0
    skor_negatif = 0

    for ulasan in daftar_ulasan:
        for kata in ulasan.split():
            if kata in kata_positif:
                skor_positif += 1
            if kata in kata_negatif:
                skor_negatif += 1

    print(f"Skor positif : {skor_positif}")
    print(f"Skor negatif : {skor_negatif}")

    if skor_positif > skor_negatif:
        print("Hasil: Ulasan cenderung POSITIF")
    elif skor_negatif > skor_positif:
        print("Hasil: Ulasan cenderung NEGATIF")
    else:
        print("Hasil: Ulasan NETRAL (skor positif dan negatif sama)")


# ---------- Fitur 3: Kata Paling Sering Muncul ----------
def frekuensi_kata():
    print("\n=== FITUR 3: KATA PALING SERING MUNCUL ===")
    if not cek_ada_ulasan():
        return

    daftar_kata = ambil_semua_kata()

    frekuensi = {}
    for kata in daftar_kata:
        frekuensi[kata] = frekuensi.get(kata, 0) + 1

    terurut = sorted(frekuensi.items(), key=lambda x: x[1], reverse=True)

    print("Top 3 kata terpopuler:")
    for peringkat, (kata, jumlah) in enumerate(terurut[:3], start=1):
        print(f"{peringkat}. {kata} -> {jumlah} kali")


# ---------- Fitur 4: Cek Keunikan Kata ----------
def cek_keunikan():
    print("\n=== FITUR 4: CEK KEUNIKAN KATA ===")
    if not cek_ada_ulasan():
        return

    daftar_kata = ambil_semua_kata()
    print(f"Total jumlah kata      : {len(daftar_kata)}")
    print(f"Total jumlah kata unik : {len(set(daftar_kata))}")


# ---------- Menu Utama ----------
def tampilkan_menu():
    print("\n==============================")
    print("   ANALISIS ULASAN PENGGUNA")
    print("==============================")
    print("1. Input & Validasi Ulasan")
    print("2. Analisis Sentimen Sederhana")
    print("3. Kata Paling Sering Muncul")
    print("4. Cek Keunikan Kata")
    print("5. Keluar")


def main():
    while True:
        tampilkan_menu()
        try:
            pilihan = int(input("Pilih menu (1-5): "))
        except ValueError:
            print("[ERROR] Input harus berupa angka 1-5!")
            continue
        except (EOFError, KeyboardInterrupt):
            print("\nProgram dihentikan. Sampai jumpa!")
            break

        if pilihan == 1:
            input_ulasan()
        elif pilihan == 2:
            analisis_sentimen()
        elif pilihan == 3:
            frekuensi_kata()
        elif pilihan == 4:
            cek_keunikan()
        elif pilihan == 5:
            print("\nTerima kasih telah menggunakan program ini. Sampai jumpa!")
            break
        else:
            print("[ERROR] Pilihan tidak tersedia. Pilih angka 1-5.")


if __name__ == "__main__":
    main()